# Fallow

[Fallow](https://github.com/fallow-rs/fallow) finds complex, unused, and
duplicated code in TypeScript and JavaScript. Treat what it reports as places to
look, not scores to lower. Run `fallow` if it's installed, or else through the
project's package runner, like `pnpm dlx fallow`, and read its JSON.

- **Complexity:** list every function, worst first:

  ```sh
  fallow health --complexity --production --max-cyclomatic 0 --max-cognitive 0 \
    --sort cognitive --report-only --format json
  ```

  With the thresholds at zero, every function counts as over them, so ignore
  `exceeded` and `severity`. `--production` leaves out tests, and
  `--complexity-breakdown` shows which constructs raise a function's score.

- **Unused code:** `fallow dead-code --format json` exits 1 whenever it finds
  something, even when the run itself worked. Check each finding before you
  delete anything:
  - An unused export is often still used in its own file, so only the `export`
    keyword is unneeded.
  - Files that tools load by convention, like config files, show up as unused.
  - `fallow dead-code --trace <file>:<export>` explains why something counts as
    unused.

- **Duplication:** `fallow dupes --format json`. Keep its default minimum clone
  size; smaller ones flag nearly every line.
