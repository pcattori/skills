# TypeScript and JavaScript

## Defaults

Use these for new projects. Keep a project's existing tooling unless asked to
migrate.

- **Runtime:** [Node.js](https://nodejs.org/), current LTS - major version only in `package.json` > `devEngines.runtime`

- **Package manager:** [pnpm](https://pnpm.io/), latest stable - exact version in `package.json` > `packageManager`

- **Development tooling:** [Vite+](https://viteplus.dev/) - use tasks instead of `package.json` scripts

### Cloudflare Workers

Use these for new Workers projects. Keep an existing deployment setup unless
asked to migrate.

- **CLI and config:** Use the [Cloudflare CLI (`cf`)](https://developers.cloudflare.com/cf/)
  v1 release candidate or newer with
  [`cloudflare.config.ts`](https://developers.cloudflare.com/cf/projects/cloudflare-config/),
  not Wrangler with `wrangler.config.ts`.

- **Vite (including Vite+):** Add `cloudflare()` from
  [`@cloudflare/vite-plugin`](https://developers.cloudflare.com/workers/vite-plugin/)
  to `vite.config.ts` so development runs in the Workers runtime. Use
  [plugin v2.0.0-rc.0 or newer](https://developers.cloudflare.com/changelog/product/cf/)
  with the `cf` 1.0 RC, and keep the Worker configuration in
  `cloudflare.config.ts`.

## Testing

### Source-code fixtures

- **Dedented templates:** use `dedent` for embedded text or code.
  Use import aliases for syntax highlighted tagged templates. For example, `ts` alias for embedded TypeScript code.

- **Comparable layout:** put fixture contents on lines between separate opening
  and closing backtick lines, even when the source itself is a single line.

- **Relative indentation:** indent fixtures with the surrounding test code;
  preserve the source's internal indentation relative to that common margin.

- **Exact bytes:** use explicit escapes when bytes such as tabs or CRLF line
  endings are the behavior under test, rather than letting dedentation alter them.

```ts
import ts from "dedent";

const fixture = {
  input: ts`
    type IsString<T> = T extends string ? true : false;
  `,
  output: ts`
    type IsString<T> =
      T extends string ? true :
      false;
  `,
};
```

## Simplifying

[Fallow](https://github.com/fallow-rs/fallow) finds complex, unused, and
duplicated code. Treat what it reports as places to look, not scores to lower.
Run `fallow` if it's installed, or else through the project's package runner,
like `pnpm dlx fallow`, and read its JSON.

- **Complexity:** list every function's cyclomatic and cognitive complexity,
  worst cognitive first:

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
