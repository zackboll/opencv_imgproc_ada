/* Real Chromium qualification of the released static source view. */
const {chromium} = require(process.env.PLAYWRIGHT_MODULE);
const assert = require('node:assert/strict');
const {readFileSync, writeFileSync} = require('node:fs');
const {resolve} = require('node:path');
const {createHash} = require('node:crypto');

const base = process.env.DOC_URL;
const proof = JSON.parse(readFileSync(process.env.DOC_SOURCE_NAVIGATION));
const api = `${base}api/${proof.native_page}`;
const stem = 'opencv-image_processing';
const source = ext => `${base}api/source/qualification-public/${stem}.${ext}.html`;
const bytes = Object.fromEntries(['ads', 'adb'].map(ext => [ext,
  readFileSync(resolve(__dirname, `../src/${stem}.${ext}`))]));
const hash = value => createHash('sha256').update(value).digest('hex');
const name = row => row.name.split('.').pop();
const line = (ext, n) => bytes[ext].toString().split('\n')[n - 1] + '\n';
const report = {passed: false, campaigns: []};

async function target(page, ext, n) {
  await page.waitForURL(`${source(ext)}#L${n}`);
  const active = page.locator(`#L${n}:target`);
  await active.waitFor();
  assert.equal(await active.textContent(), line(ext, n));
}

async function keyboard(link) {
  await link.focus();
  // Set keyboard modality even when the preceding action was a mouse click.
  await link.press('Tab');
  await link.focus();
  assert.equal(await link.evaluate(e => e === e.ownerDocument.activeElement && e.matches(':focus-visible')), true);
  await link.press('Enter');
}

async function qualifyView(page, ext, n, context) {
  await target(page, ext, n);
  const code = page.locator('pre.source-code code');
  assert.equal(hash(await code.textContent()), hash(bytes[ext]));
  const layout = await page.evaluate(() => {
    const code = document.querySelector('pre.source-code');
    const keyword = code.querySelector('.ada-keyword');
    return {width: document.documentElement.clientWidth, scroll: document.documentElement.scrollWidth,
      foreground: getComputedStyle(code).color, keyword: getComputedStyle(keyword).color,
      background: getComputedStyle(document.body).backgroundColor, script: !!document.querySelector('script')};
  });
  assert.ok(layout.scroll <= layout.width + 1);
  assert.notEqual(layout.keyword, layout.foreground);
  assert.equal(layout.script, false);
  const selected = await code.evaluate((element, id) => {
    const range = document.createRange();
    range.selectNodeContents(element.querySelector(id));
    const selection = window.getSelection();
    selection.removeAllRanges(); selection.addRange(range);
    return selection.toString();
  }, `#L${n}`);
  assert.equal(selected.trimEnd(), line(ext, n).trimEnd());
  // Exercise the OS shortcut and Chromium clipboard on this site's origin.
  await context.grantPermissions(['clipboard-read', 'clipboard-write'], {origin: new URL(base).origin});
  await page.keyboard.press('Control+c');
  await page.waitForFunction(async expected => (await navigator.clipboard.readText()).trimEnd() === expected,
    line(ext, n).trimEnd(), {timeout: 5000});
  return layout.background;
}

async function browse(browser, width, colorScheme, javaScriptEnabled) {
  const context = await browser.newContext({viewport: {width, height: 900}, colorScheme, javaScriptEnabled});
  try {
    const page = await context.newPage();
    const errors = [], offsite = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('response', r => { if (r.status() >= 400 && !r.url().endsWith('/favicon.ico')) errors.push(r.url()); });
    page.on('request', r => { if (!r.url().startsWith(base)) offsite.push(r.url()); });
    await page.goto(api);
    await keyboard(page.getByRole('heading', {level: 1}).locator('+ a'));
    const specBackground = await qualifyView(page, 'ads', proof.package.line, context);
    await keyboard(page.locator('nav p a'));
    const bodyBackground = await qualifyView(page, 'adb', proof.package.body_line, context);
    await page.goBack();
    await target(page, 'ads', proof.package.line);
    await page.goBack();
    await page.waitForURL(api);
    await keyboard(page.locator('h1 + a + a'));
    await target(page, 'adb', proof.package.body_line);

    const representative = proof.declarations.filter(row =>
      ['Gaussian_Blur', 'Find_Contours', 'Phase_Correlate', 'Get_Contour', 'Histogram_Binning'].includes(name(row)));
    assert.equal(representative.length, 6);
    for (const row of representative) {
      const heading = `h4[id="${row.anchor}"]`;
      await page.goto(`${base}api/index.html`);
      if (javaScriptEnabled) await page.locator('#package-search').fill(name(row));
      await page.locator(`.operation-group a[href$="#${row.anchor}"]`).click();
      const frame = page.frameLocator('iframe[name="document-content"]');
      await frame.locator(`${heading}:target`).waitFor();
      assert.equal(await frame.locator(`${heading}:target`).textContent(), name(row));
      assert.equal(await frame.locator(`${heading} + a + a.view-source`).count(), row.body_line ? 1 : 0);
      await keyboard(frame.locator(`${heading} + a.view-source`));
      await target(page, 'ads', row.line);
      await page.reload();
      await target(page, 'ads', row.line);
      if (row.body_line) {
        await page.getByText('Corresponding operations', {exact: true}).click();
        await keyboard(page.locator(`nav li:has(a[href="#L${row.line}"]) a`).nth(1));
        await target(page, 'adb', row.body_line);
        await page.reload();
        await target(page, 'adb', row.body_line);
        if (row.gnat_completion.form === 'expression') {
          assert.match(await page.locator(`#L${row.body_line + 1}`).textContent(), /is \(Value\.Binning\)/);
        }
        await page.getByText('Corresponding operations', {exact: true}).click();
        await keyboard(page.locator(`nav li:has(a[href="#L${row.body_line}"]) a`).nth(1));
        await target(page, 'ads', row.line);
        await page.goBack();
        await target(page, 'adb', row.body_line);
        await page.goBack();
        await target(page, 'ads', row.line);
      }
      await page.goBack();
      await page.waitForURL(url => url.pathname.endsWith('/api/index.html'));
    }
    assert.deepEqual(errors, []);
    assert.deepEqual(offsite, []);
    return {width, colorScheme, javaScriptEnabled, specBackground, bodyBackground,
      packageDestinations: 2, overloads: representative.filter(row => name(row) === 'Phase_Correlate').length,
      operationJourneys: representative.length, reciprocalJourneys: representative.filter(row => row.body_line).length,
      directReloads: true, clipboard: true, focus: true, externalRequests: 0};
  } finally {
    await context.close();
  }
}

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME, headless: true});
  try {
    report.chromium = browser.version();
    for (const width of [1280, 390]) for (const color of ['light', 'dark']) for (const js of [true, false]) {
      report.campaigns.push(await browse(browser, width, color, js));
      console.log(`PASS source navigation ${width}px ${color} JS=${js}`);
    }
    for (const key of ['specBackground', 'bodyBackground']) {
      assert.notEqual(report.campaigns.find(c => c.colorScheme === 'light')[key],
        report.campaigns.find(c => c.colorScheme === 'dark')[key]);
    }
    report.passed = true;
  } catch (error) {
    report.error = error.stack;
    console.error(error);
    process.exitCode = 1;
  } finally {
    await browser.close();
    if (process.env.DOC_SOURCE_BROWSER_REPORT) {
      writeFileSync(process.env.DOC_SOURCE_BROWSER_REPORT, JSON.stringify(report, null, 2) + '\n');
    }
  }
})();