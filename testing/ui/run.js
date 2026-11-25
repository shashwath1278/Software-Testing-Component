const path = require("path");
const taiko = require("taiko");

const BASE = "http://127.0.0.1:3001";
const shots = path.join(__dirname, "..", "..", "Software-Testing-Portfolio", "09_Evidence", "screenshots");
const results = [];

async function shot(name) {
  await taiko.screenshot({ path: path.join(shots, name), fullPage: true });
}

async function step(id, fn) {
  try {
    await fn();
    results.push(`${id}\tPASS`);
    console.log(`${id}\tPASS`);
  } catch (error) {
    results.push(`${id}\tFAIL\t${error.message}`);
    console.log(`${id}\tFAIL\t${error.message}`);
  }
}

(async () => {
  await taiko.openBrowser({ headless: true, args: ["--window-size=1280,900"] });
  try {
    await step("UI-01", async () => {
      await taiko.goto(BASE);
      await taiko.text("Dashboard").exists(15000, 500);
      await taiko.text("Meera Iyer").exists(15000, 500);
      await shot("ui-01-dashboard.png");
    });

    await step("UI-02", async () => {
      await taiko.goto(`${BASE}/customers`);
      await taiko.text("Meera Iyer").exists(15000, 500);
      await taiko.write("Portfolio Tester", taiko.into(taiko.textBox({ id: "name" })));
      await taiko.write("Field Notes", taiko.into(taiko.textBox({ id: "company" })));
      await taiko.write("portfolio@test.example", taiko.into(taiko.textBox({ id: "email" })));
      await taiko.click("Save customer");
      await taiko.text("Portfolio Tester").exists(15000, 500);
      await shot("ui-02-customer-added.png");
    });

    await step("UI-03", async () => {
      await taiko.write("zzzz-no-such", taiko.into(taiko.textBox({ placeholder: "Search name, company, or email" })));
      await taiko.press("Enter");
      await taiko.text("No customers match that search.").exists(10000, 400);
      await shot("ui-03-search-miss.png");
    });

    await step("UI-04", async () => {
      await taiko.goto(`${BASE}/customers`);
      await taiko.click("Meera Iyer");
      await taiko.text("Follow-ups").exists(15000, 500);
      await taiko.write("Asked about the winter fabric order.", taiko.into(taiko.$("#body")));
      await taiko.click("Add follow-up");
      await taiko.text("Asked about the winter fabric order.").exists(15000, 500);
      await shot("ui-04-customer-note.png");
    });

    await step("UI-05", async () => {
      await taiko.goto(`${BASE}/deals`);
      await taiko.text("Winter fabric order").exists(15000, 500);
      await taiko.dropDown({ "aria-label": "Stage for Winter fabric order" }).select("won");
      await shot("ui-05-deal-stage.png");
    });
  } finally {
    await taiko.closeBrowser();
  }
  const failed = results.filter((line) => line.includes("\tFAIL")).length;
  console.log(`TOTAL\t${results.length}\tFAIL ${failed}`);
  process.exit(failed ? 1 : 0);
})();
