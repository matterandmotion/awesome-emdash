# Contributing to Awesome EmDash

Awesome EmDash is a map of the EmDash ecosystem: what EmDash can do and what's available for it. It's for developers and for people building sites with AI agents. Additions, fixes, and corrections are welcome.

Please note that this project is released with a [Contributor Code of Conduct](code-of-conduct.md). By participating in this project you agree to abide by its terms.

## What gets listed

An entry is listed if it meets all of these:

1. **About EmDash.** It's built for EmDash, or substantially about it. General Astro or Cloudflare tools belong in [Awesome Astro](https://github.com/one-aalam/awesome-astro), unless EmDash sites specifically rely on them.
2. **Live and new.** The link works, and the item isn't already listed under another link.
3. **Explains itself.** It has a README or page that says what it does. Other languages are fine; say which one in the description.
4. **Real.** No test deploys, "trying EmDash" repos, unchanged forks, or empty repos.
5. **Useful to someone running an EmDash site.**

Stars, age, a license, and public source code are not required. EmDash is young, so we don't ask for proof that something works. Instead, [labels](#labels) say what we know about each entry.

A few more rules:

- **Plugins on the registry.** The [plugin registry](https://plugins.emdashcms.com/) already lists every published plugin, so this list doesn't repeat it. A registry plugin is added when it links a public source repository and has shipped at least one update (two or more releases). A plugin that does something no listed entry does can be added after its first release; say what it adds in your pull request. Each plugin section links to a registry search for everything else, and the monthly health check lists registry plugins that newly meet this rule.
- **Articles and videos** should be substantive and focused on EmDash. For news events, we keep the official post and a few distinct takes.
- **Sites in What People Build** should be live, visibly built with EmDash, and have real content rather than a demo.
- **Your own project** is welcome. Just say so in your pull request.
- **No** affiliate links, "deal" pages, or link shorteners.

## One entry per item

Each item gets its own entry, in the section where a reader would look for it. A publisher can have several entries, and one pull request can add several items from the same publisher.

Only true duplicates are merged: when the same item has several links (repository, registry page, npm package), it gets one entry, with the extra links after the description.

## Entry format

```markdown
- [Name](https://main-link) - Description. ([Source](https://...), [npm](https://...)) *Labels*
```

- **Main link:** the project's repository or homepage. Use its registry page only if there's no repository.
- **Separator:** a hyphen with spaces (` - `), not an em dash.
- **Extra links** (source, npm, demo) go in parentheses after the description. A registry link becomes the link on the *Admin install* label instead.
- **Description:** one or two sentences, ending with a period.
  - Use the project's own technical terms. Precise beats simple: "Japanese bigram site search for Node deployments where built-in FTS5 search cannot run" tells a developer what they need to know.
  - No marketing words, such as "comprehensive", "production-ready", "powerful", "seamless", "turnkey", "lightweight", or "modern".
  - Don't start with the item's name.
  - Say "Native EmDash plugin" for plugins that are added in code as npm packages. Don't write "Sandboxed plugin" when the entry has the *Admin install* label, since the label already says so.
  - If the item isn't in English, say which language.
- **Order:** sections of community projects (plugins, themes, tools, sites) are alphabetical. Official, documentation, and article sections keep their existing order.

## Labels

Labels at the end of an entry tell readers how to install it and what to watch out for.

| Label | Meaning | Set by |
| --- | --- | --- |
| *Admin install* | Listed on the plugin registry, so a site admin can install it from the admin panel. The label links to the registry page: `*[Admin install](https://plugins.emdashcms.com/plugins/...)*` | Health check |
| *External account* | Needs an account with another company's service (free or paid), such as an email provider or payment processor. Cloudflare and self-hostable options don't count. | You |
| *Paid* | The item itself costs money. | You |
| *Pre-1.0* | Its `package.json` only allows EmDash 0.x, so it may not work on a current site. | Health check |
| *Inactive* | No commits or releases in the last six months. | Health check |
| *Closed source* | No public source code. | Health check |

Several labels share one set of asterisks, separated by ` · `, for example `*[Admin install](...) · External account*`. Add *External account* and *Paid* yourself when they apply. A monthly health check keeps the other labels up to date and opens a pull request when they change.

## Keeping the list current

- Entries still marked *Pre-1.0* after **December 27, 2026** move to a "Not Yet Updated for 1.x" section, grouped by the section they came from. Once the project's `package.json` allows EmDash 1.x, the monthly health check moves it back. No pull request is needed.
- Entries that stay *Inactive* for 12 months or more are removed.
- Archived or deleted projects are removed, and moved ones are re-pointed.
- A weekly link check opens an issue when links break.

To report a broken link, a wrong label, or an entry that should be removed, [open an issue](https://github.com/matterandmotion/awesome-emdash/issues/new/choose).

## Using AI tools

This list is maintained with help from AI agents. They search GitHub, npm, and the plugin registry for new projects and draft descriptions, and a maintainer checks and approves every change.

Contributions made with AI tools are welcome on the same terms. Before you open a pull request, check it yourself:

- Every link opens the project it names.
- The description matches what the project's own README or page says, not what the tool guessed.
- The labels are right.

If an AI tool wrote most of your pull request, say so (the template has a checkbox for it). Pull requests that no one has checked, such as bulk submissions an agent opens on its own, will be closed.

## How to submit

1. Fork the repository and create a branch.
2. Edit `README.md`: add your entry to the right section, following the format above.
3. Run the linter with `npx awesome-lint`. It also runs automatically on your pull request, along with a check of any links you added.
4. Open a pull request. The template has a short checklist.

By contributing, you agree that your contribution is released under [CC0](LICENSE), like the rest of the list.
