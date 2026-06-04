window.VETAPP_CONFIG = Object.assign(
  {
    datasetUrl: "",
    datasetLabel: "",
    apiBaseUrl: "",
    useServerApi: true,
    mobileMode: false,
    enableServiceWorker: false,
    hideExternalLinks: false,
  },
  window.VETAPP_CONFIG || {}
);
