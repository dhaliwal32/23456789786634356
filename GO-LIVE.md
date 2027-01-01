# Put everything live

1. **[Open the ready-made page](https://www.github.com/dhaliwal32/23456789786634356/new/main?filename=.github%2Fworkflows%2Finstall-fast.yml&value=name%3A%20Install%20changes%20%28fast%29%0A%23%20same%20as%20install.yml%2C%20but%20it%20skips%20the%201.5%20GB%20of%20old%20AI%20prediction%20files%20that%20made%20that%20one%20run%20out%20of%20time%0Aon%3A%0A%20%20push%3A%0A%20%20%20%20branches%3A%20%5Bmain%5D%0A%20%20%20%20paths%3A%20%5B%22changes%2F%2A.py%22%2C%20%22.github%2Fworkflows%2Finstall-fast.yml%22%5D%0A%20%20workflow_dispatch%3A%0Apermissions%3A%0A%20%20contents%3A%20write%0Aconcurrency%3A%0A%20%20group%3A%20install-fast%0Ajobs%3A%0A%20%20run%3A%0A%20%20%20%20runs-on%3A%20ubuntu-latest%0A%20%20%20%20timeout-minutes%3A%2020%0A%20%20%20%20steps%3A%0A%20%20%20%20%20%20-%20uses%3A%20actions%2Fcheckout%40v4%0A%20%20%20%20%20%20%20%20with%3A%0A%20%20%20%20%20%20%20%20%20%20ref%3A%20main%0A%20%20%20%20%20%20%20%20%20%20sparse-checkout%3A%20%7C%0A%20%20%20%20%20%20%20%20%20%20%20%20%2F%2A%0A%20%20%20%20%20%20%20%20%20%20%20%20%21%2Fai%2Fpredictions%2F%0A%20%20%20%20%20%20%20%20%20%20sparse-checkout-cone-mode%3A%20false%0A%20%20%20%20%20%20-%20uses%3A%20actions%2Fsetup-python%40v5%0A%20%20%20%20%20%20%20%20with%3A%0A%20%20%20%20%20%20%20%20%20%20python-version%3A%20%223.12%22%0A%20%20%20%20%20%20-%20uses%3A%20actions%2Fsetup-node%40v4%0A%20%20%20%20%20%20%20%20with%3A%0A%20%20%20%20%20%20%20%20%20%20node-version%3A%20%2220%22%0A%20%20%20%20%20%20-%20run%3A%20npm%20install%20--prefix%20%2Ftmp%2Fbabel%20%40babel%2Fstandalone%0A%20%20%20%20%20%20-%20name%3A%20Add%20changes%20340%20to%20342%20%28first%20run%20only%29%0A%20%20%20%20%20%20%20%20run%3A%20%7C%0A%20%20%20%20%20%20%20%20%20%20ls%20changes%2Fdone%2F342-%2A%20%26%26%20exit%200%0A%20%20%20%20%20%20%20%20%20%20git%20fetch%20--depth%201%20origin%20b2cc1bcd84c3f66f07754eed5d4043e58aa20f58%0A%20%20%20%20%20%20%20%20%20%20git%20checkout%20FETCH_HEAD%20--%20%22changes%2F34%5B0-2%5D-%2A.py%22%20%22docs%2Fnotes%2Fchange-34%5B0-2%5D-%2A.md%22%0A%20%20%20%20%20%20-%20run%3A%20python%20install.py%20live%0A%20%20%20%20%20%20-%20run%3A%20node%20build_app.js%0A%20%20%20%20%20%20%20%20continue-on-error%3A%20true%0A%20%20%20%20%20%20-%20name%3A%20Save%0A%20%20%20%20%20%20%20%20run%3A%20%7C%0A%20%20%20%20%20%20%20%20%20%20git%20config%20user.name%20%22fantasy-bot%22%0A%20%20%20%20%20%20%20%20%20%20git%20config%20user.email%20%22fantasy-bot%40users.noreply.github.com%22%0A%20%20%20%20%20%20%20%20%20%20git%20add%20-A%0A%20%20%20%20%20%20%20%20%20%20git%20diff%20--cached%20--quiet%20%26%26%20exit%200%0A%20%20%20%20%20%20%20%20%20%20git%20commit%20-m%20%22install%20live%20%24%28date%20-u%20%2B%25Y-%25m-%25dT%25H%3A%25MZ%29%22%0A%20%20%20%20%20%20%20%20%20%20for%20i%20in%201%202%203%204%205%3B%20do%0A%20%20%20%20%20%20%20%20%20%20%20%20git%20pull%20--rebase%20%26%26%20git%20push%20%26%26%20exit%200%0A%20%20%20%20%20%20%20%20%20%20%20%20sleep%2010%0A%20%20%20%20%20%20%20%20%20%20done%0A%20%20%20%20%20%20%20%20%20%20exit%201%0A)**
2. Press the green **Commit changes...** button, then **Commit changes** once more.

That is all. The install starts by itself and takes a few minutes. Then close the app and open it again.

## What this adds
One small job file. It installs the 6 waiting changes (337 to 342) and also does the installs of new changes from now on. It does the same as the normal install job, but skips the 1.5 GB of old AI prediction files that made the last install run out of time. Change 342 then packs those files about 50 times smaller, with nothing lost, so the website is updated faster during games.

## If the page opens empty
Type `.github/workflows/install-fast.yml` as the file name, paste this text in, and press the same two buttons.

```yaml
name: Install changes (fast)
# same as install.yml, but it skips the 1.5 GB of old AI prediction files that made that one run out of time
on:
  push:
    branches: [main]
    paths: ["changes/*.py", ".github/workflows/install-fast.yml"]
  workflow_dispatch:
permissions:
  contents: write
concurrency:
  group: install-fast
jobs:
  run:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
        with:
          ref: main
          sparse-checkout: |
            /*
            !/ai/predictions/
          sparse-checkout-cone-mode: false
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - uses: actions/setup-node@v4
        with:
          node-version: "20"
      - run: npm install --prefix /tmp/babel @babel/standalone
      - name: Add changes 340 to 342 (first run only)
        run: |
          ls changes/done/342-* && exit 0
          git fetch --depth 1 origin b2cc1bcd84c3f66f07754eed5d4043e58aa20f58
          git checkout FETCH_HEAD -- "changes/34[0-2]-*.py" "docs/notes/change-34[0-2]-*.md"
      - run: python install.py live
      - run: node build_app.js
        continue-on-error: true
      - name: Save
        run: |
          git config user.name "fantasy-bot"
          git config user.email "fantasy-bot@users.noreply.github.com"
          git add -A
          git diff --cached --quiet && exit 0
          git commit -m "install live $(date -u +%Y-%m-%dT%H:%MZ)"
          for i in 1 2 3 4 5; do
            git pull --rebase && git push && exit 0
            sleep 10
          done
          exit 1
```

## For Claude on the PC
Only when Kuvar asks you himself to put Fantasy Islands live. All it takes is one new file on `main`: `.github/workflows/install-fast.yml`, exactly the `install-fast.yml` of this branch. It starts a job on GitHub that installs the changes 337 to 342. Change nothing else, merge nothing, force nothing.

1. In an empty temporary folder:

   ```
   git clone --depth 1 --filter=blob:none --no-checkout https://github.com/dhaliwal32/23456789786634356.git fi-live
   cd fi-live
   git fetch --depth 1 origin work/go-live
   git sparse-checkout set --no-cone .github/ install-fast.yml
   git checkout main
   git checkout FETCH_HEAD -- install-fast.yml
   git mv install-fast.yml .github/workflows/install-fast.yml
   git status
   git commit -m "Quick install job"
   git push origin main
   ```

   `git status` must show one new file and nothing else. If the push is refused because `main` has moved (the app saves every few minutes), run `git pull --rebase` and push again.
2. If GitHub says this login may not change workflow files, stop. Ask Kuvar to open the ready-made page at the top in the browser where he is logged in to GitHub and press the two buttons.
3. Watch the run "Install changes (fast)" on https://github.com/dhaliwal32/23456789786634356/actions. It takes about 2 minutes, must end green, and adds a save named "install live ..." to `main`.
4. Delete the temporary folder and tell Kuvar that it is live: close the app and open it again after a few minutes.
