# Publishing the GitHub Wiki

The `wiki/` directory is the version-controlled source of the Wiki. The actual GitHub Wiki is a separate Git repository. Copying `wiki/` into the main repository does **not** publish the Wiki.

1. Create or open the intended GitHub repository. Enable Wikis in Settings if supported by the repository plan and visibility.
2. Open the Wiki tab and create/save the first Home page to initialize the Wiki repository.
3. From a directory outside the LattiK checkout, clone the Wiki repository:

   ```sh
   git clone https://github.com/Rejean-McCormick/LattiK.wiki.git LattiK-wiki
   ```

4. Copy the Markdown files from the main repository's `wiki/` directory (or the separate Wiki ZIP) into `LattiK-wiki/`, including `Home.md`, `_Sidebar.md` and `_Footer.md`. Preserve unrelated existing pages. Review the changes before committing. On a POSIX shell, after adjusting the paths to your local checkout:

   ```sh
   cp /path/to/LattiK/wiki/*.md LattiK-wiki/
   cd LattiK-wiki
   git status --short
   git diff
   git add -- *.md
   git commit -m "Publish LattiK English documentation"
   git push
   ```

5. Open the Wiki and check links and diagrams. Use your actual repository owner/name if different; update repository links in the Wiki accordingly.

Review publication rights first. The Wiki intentionally omits course-specific assessment details and private archive filenames. No source data, private corpus or course material is packaged. The Wiki remains architectural documentation, not an implementation or proof of runtime readiness.
