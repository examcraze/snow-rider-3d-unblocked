# Snow Rider 3D Unblocked

Static GitHub Pages game directory adapted from the supplied template.

## Before publishing

1. Extract the ZIP. Upload the contents of this directory to your new repository, not an extra enclosing directory.
2. Configure the real website URL on your computer (Python 3 required):

   ```bash
   python setup_site.py "https://YOUR-ACCOUNT.github.io/YOUR-REPOSITORY/" --email "YOUR-PUBLIC-EMAIL"
   ```

   Replace both example placeholders with real values. Omit the email option if you don't yet have a contact address. The script writes self-referencing canonical tags and Open Graph URLs, generates sitemap.xml and updates robots.txt. The duplicate game page of Snow Rider 3D is kept playable but excluded from indexing in favor of the homepage. The script can be rerun after a domain change.
3. In GitHub repository settings, enable Pages for your deployment branch and root folder.
4. Test all embedded games and publish only content you have rights to embed. Games and thumbnails are supplied by external hosts; their availability, privacy practices and mobile support are outside the directory's control.
5. Verify privacy, terms, DMCA and contact content for your actual operation.

## Included

- Homepage with the provided Snow Rider 3D iframe and original instructions, controls, tips and FAQs.
- 443 existing individual playable game pages and 18 category pages, preserving their distinct names.
- About, Contact, Privacy, DMCA and Terms pages.
- Relative internal links for both root and project-path GitHub Pages deployment.
- Unique titles and descriptions, Open Graph and Twitter metadata, and basic website structured data.
- Static hosting support (.nojekyll).

Inherited ad and analytics publisher IDs have been removed from active HTML and ads.txt to prevent unintended account attribution. Add your verified site-specific configuration if required, then update the privacy disclosures. Existing visual layout and external game embeds are retained. Old links to nonexistent game pages were removed rather than inventing new game sources. The contact page is intentionally honest about the missing email; the original fake submission form did not have a backend.

A deployed URL was not provided at build time; sitemap and absolute canonical/OG URLs are created by setup_site.py rather than guessing a site address.
