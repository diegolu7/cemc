function loadAnalyticsScript(url) {
  const script = document.createElement('script');
  script.async = true;
  script.src = url;
  document.head.append(script);
}

const containerId = document.currentScript.dataset.gtm;
if (containerId) {
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
  loadAnalyticsScript('https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(containerId));
}

window.clarity = window.clarity || function () {
  (window.clarity.q = window.clarity.q || []).push(arguments);
};
loadAnalyticsScript('https://www.clarity.ms/tag/zn2w0aub3v');
