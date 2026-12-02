// This showcase has one calculation mode and two pages.
const normalizedView = true;
function resultsURL(path) {
 const url = new URL(path, location.origin);
 url.searchParams.set('normalized', 'true');
 return url.pathname + url.search;
}
for(const link of document.querySelectorAll('.public-nav a')) {
 if(link.getAttribute('href')===location.pathname)link.setAttribute('aria-current','page');
}
