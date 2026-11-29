<?xml version="1.0" encoding="utf-8"?>
<!-- Styles releases.atom when opened directly in a browser that still supports
     XSLT. Feed readers ignore this. releases.html is the fallback for the rest. -->
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:atom="http://www.w3.org/2005/Atom">
  <xsl:output method="html" encoding="utf-8"/>
  <xsl:template match="/atom:feed">
    <html lang="en">
      <head>
        <meta charset="utf-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1"/>
        <title><xsl:value-of select="atom:title"/></title>
        <style>
          :root { color-scheme: light dark; --fg:#1f2328; --muted:#59636e; --bg:#f6f8fa; --card:#fff; --line:#d1d9e0; --link:#0969da; }
          @media (prefers-color-scheme: dark) { :root { --fg:#e6edf3; --muted:#9198a1; --bg:#0d1117; --card:#151b23; --line:#3d444d; --link:#4493f8; } }
          body { font: 16px/1.55 -apple-system, system-ui, sans-serif; color: var(--fg); background: var(--bg); max-width: 760px; margin: 0 auto; padding: 24px 16px; }
          a { color: var(--link); }
          header p { color: var(--muted); margin: 4px 0; }
          .note { background: var(--card); border: 1px solid var(--line); border-radius: 8px; padding: 10px 14px; font-size: 14px; }
          code.url { word-break: break-all; }
          details { background: var(--card); border: 1px solid var(--line); border-radius: 8px; margin: 12px 0; padding: 12px 16px; }
          summary { cursor: pointer; list-style: none; }
          summary::-webkit-details-marker { display: none; }
          summary h2 { font-size: 18px; margin: 0; }
          .meta, .desc { color: var(--muted); font-size: 14px; margin: 2px 0 0; }
          .content { font-size: 15px; border-top: 1px solid var(--line); margin-top: 12px; overflow-x: auto; }
          .content img { max-width: 100%; height: auto; }
          .content pre { background: var(--bg); padding: 10px; border-radius: 6px; overflow-x: auto; }
          .content table { border-collapse: collapse; }
          .content th, .content td { border: 1px solid var(--line); padding: 4px 8px; }
        </style>
      </head>
      <body>
        <header>
          <h1><xsl:value-of select="atom:title"/></h1>
          <p><xsl:value-of select="atom:subtitle"/></p>
          <p class="note">This is an Atom feed. Subscribe by adding this address to your feed reader:<br/>
            <code class="url"><xsl:value-of select="atom:link[@rel='self']/@href"/></code></p>
        </header>
        <main>
          <xsl:for-each select="atom:entry">
            <details>
              <xsl:if test="position() = 1"><xsl:attribute name="open">open</xsl:attribute></xsl:if>
              <summary>
                <h2><xsl:value-of select="atom:title"/></h2>
                <p class="meta"><xsl:value-of select="substring(atom:published, 1, 10)"/> · <a href="{atom:link/@href}">View on GitHub</a></p>
                <xsl:if test="atom:summary"><p class="desc"><xsl:value-of select="atom:summary"/></p></xsl:if>
              </summary>
              <div class="content"><xsl:value-of select="atom:content"/></div>
            </details>
          </xsl:for-each>
        </main>
        <script>
          // Release notes arrive as escaped HTML; render them. (Firefox ignores
          // disable-output-escaping, so do it in script instead.)
          document.querySelectorAll('.content').forEach(function (el) { el.innerHTML = el.textContent; });
        </script>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
