# Contributing

Thank you for helping to keep this list useful.

## What belongs here

**Required:**

- An open-source license approved by the OSI. For datasets and models, a stated open data or model license.
- Public source code, or public data for datasets and official legal data services.
- A clear README.
- A direct use in legal work. General-purpose tools belong here only if they add something the short [General-Purpose Building Blocks](README.md#general-purpose-building-blocks) section lacks.
- A commit in the last 12 months. Datasets, benchmarks and models are exempt because they are often finished work.

**Helpful:** tests, usage examples and evidence of real use.

**Not included:** closed-source or paid-only services, abandoned tools and duplicates.

## How to add an entry

1. Add one row to the right table in `README.md`, in alphabetical order.
2. Use the columns of that table. Most sections use:

   ```markdown
   | **[Name](https://github.com/owner/repo)** 🇺🇸 | One plain sentence on what it does | United States | MIT |
   ```

3. Add a flag only if the project is specific to a jurisdiction.
4. Update the section's count in the table of contents.
5. If you can, add the same row to `README_HE.md` in Hebrew. If not, leave it to us.
6. Open a pull request, one project per request. Tell us if you are the author; that is welcome.

Please keep descriptions factual, without marketing language, prices or star counts.

## Automatic checks

Every pull request is checked for broken links, table format, order, counts, license and recent activity. Warnings do not block a pull request; a maintainer looks at them.

To check links yourself, [install lychee](https://github.com/lycheeverse/lychee#installation) and run:

```bash
lychee README.md README_HE.md CONTRIBUTING.md
```

## Reporting a problem

Open an issue if a link is broken, a license is wrong or a project has been abandoned.

By contributing, you agree to release your contribution under [CC0 1.0](LICENSE).
