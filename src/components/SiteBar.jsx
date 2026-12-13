// The bar across the top: the app's mark and name, and links to the about page and the source.
export default function SiteBar() {
  return (
    <header className="sitebar">
      <div className="sitebar-inner">
        <a className="brand" href="/">
          <svg width="26" height="26" viewBox="0 0 32 32" aria-hidden="true">
            <rect x="4" y="6" width="20" height="22" rx="3" />
            <path className="lines" d="M8 12h12M8 16h12M8 20h8" />
            <path className="spark" d="M26 3l1.4 3.6L31 8l-3.6 1.4L26 13l-1.4-3.6L21 8l3.6-1.4z" />
          </svg>
          <span>News Search AI</span>
        </a>
        <nav aria-label="Site">
          <a href="/about/">How it works</a>
          <a href="https://github.com/purush001/news-search-stario-ai">GitHub</a>
        </nav>
      </div>
    </header>
  );
}
