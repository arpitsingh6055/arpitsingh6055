// Screenshots of Referral Scout's current UI with the sample data that ships in its repository.
//
// In a Referral-Scout checkout, first build and serve the two previews:
//   npx vite build && npx vite build --mode preview
//   node scripts/preview-network.mjs                 (side panel, port 4173)
//   python -m http.server 8099 --directory preview   (dashboard, port 8099)
// Then, with Playwright installed: node tools/capture_referral_scout.js <out dir>
const { chromium } = require('playwright');

(async () => {
  const out = process.argv[2];
  const browser = await chromium.launch();
  for (const theme of ['light', 'dark']) {
    const open = async (url, width) => {
      const page = await browser.newPage({ viewport: { width, height: 760 }, deviceScaleFactor: 2, colorScheme: theme });
      await page.goto(url);
      await page.waitForTimeout(900); // entry animations
      return page;
    };
    const jobs = await open('http://127.0.0.1:8099/preview.html#jobs', 1120);
    await jobs.screenshot({ path: `${out}/rs-jobs-${theme}.png` });

    const panel = await open(`http://127.0.0.1:4173/?screen=active&theme=${theme}`, 400);
    await panel.locator('nav').getByText('People').click();
    await panel.waitForTimeout(700);
    await panel.screenshot({ path: `${out}/rs-people-${theme}.png` });
  }
  await browser.close();
})();
