function loadAnalyticsScript(url) {
  const script = document.createElement('script');
  script.async = true;
  script.src = url;
  document.head.append(script);
}

const containerId = document.currentScript.dataset.gtm;
window.dataLayer = window.dataLayer || [];
function gtag() {
  window.dataLayer.push(arguments);
}

// Measure navigation without sending user-provided data to Google advertising.
gtag('consent', 'default', {
  ad_storage: 'denied',
  ad_user_data: 'denied',
  ad_personalization: 'denied'
});

window.dataLayer.push({ 'gtm.blocklist': ['ogt_1p_data_v2'] });
window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
loadAnalyticsScript('https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(containerId));

window.clarity = window.clarity || function () {
  (window.clarity.q = window.clarity.q || []).push(arguments);
};
loadAnalyticsScript('https://www.clarity.ms/tag/zn2w0aub3v');
