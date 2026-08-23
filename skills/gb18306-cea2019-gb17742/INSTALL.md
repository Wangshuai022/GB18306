# Install and share

## Install from GitHub

Ask Codex to run `$skill-installer` with this repository path:

```text
https://github.com/Wangshuai022/GB18306-CEA2019-GB17742/tree/main/skills/gb18306-cea2019-gb17742
```

The equivalent installer arguments are:

```text
--repo Wangshuai022/GB18306-CEA2019-GB17742 --path skills/gb18306-cea2019-gb17742
```

## Install from the ZIP archive

1. Extract the archive so the final folder is:

   ```text
   <CODEX_HOME>/skills/gb18306-cea2019-gb17742/
   ```

   On a default Windows installation, `<CODEX_HOME>` is usually `%USERPROFILE%\.codex`.
   On macOS/Linux it is usually `~/.codex`.

2. Restart Codex or start a new task so the skill catalog refreshes.

3. Invoke it with a request such as:

   ```text
   Use $gb18306-cea2019-gb17742 to calculate CEA2019 PGA, PGV and PSA station predictions.
   ```

4. Validate the recipient's selected Python environment without changing it:

   ```text
   python <CODEX_HOME>/skills/gb18306-cea2019-gb17742/scripts/smoke_test.py
   ```

   If imports are missing, the recipient may install
   `scripts/requirements.txt` into an environment they choose. The skill must not install
   packages automatically.

The skill includes source code, the CEA2019 coefficient workbook, CB14/pynga, and a public
Dingri observation sample. It does not include the approximately 1.4 GB China Vs30 grid;
portable site-correction input should contain a valid `Vs30(m/s)` column or supply an
explicit `vs30_path`.
