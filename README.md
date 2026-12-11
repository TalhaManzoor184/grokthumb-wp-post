# grokthumb-wp-post

Daily blog posts for https://grokthumbnails.com/blog/. Markdown posts in `posts/` are
published to WordPress by GitHub Actions (repo variable `WP_STATUS`: `publish` or `draft`) whenever they're pushed to `main`.

## One-time setup

1. **WordPress Application Password**
   WP Admin → Users → (an Editor/Author user) → Profile → *Application Passwords* →
   name it `github-publisher` → *Add New*. Copy the password (spaces are fine).
   A separate Author-role user is safest: it can only create/edit its own posts.

2. **GitHub secrets** — repo → Settings → Secrets and variables → Actions → *New repository secret*:
   | Name | Value |
   |---|---|
   | `WP_URL` | `https://grokthumbnails.com/blog` |
   | `WP_USER` | the WordPress username |
   | `WP_APP_PASSWORD` | the application password |

   Optional variable (same page, *Variables* tab): `WP_STATUS` = `draft` to send drafts instead of publishing.

3. Actions tab → *Publish posts to WordPress* → *Run workflow* to test.

## If the workflow fails
- **401 / "rest_not_logged_in"** on cPanel/Apache: the server strips the Authorization
  header. Add to the top of `blog/.htaccess`:
  ```
  RewriteEngine On
  RewriteRule .* - [E=HTTP_AUTHORIZATION:%{HTTP:Authorization}]
  ```
- **403 / Forbidden HTML page**: a security plugin (Wordfence, iThemes) or ModSecurity is
  blocking REST API or GitHub's IPs — allow `/blog/wp-json/` for authenticated requests.
- **Application Passwords missing in profile**: site must be on HTTPS, and no plugin may
  disable them.
