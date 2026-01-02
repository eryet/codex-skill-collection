/**
 * GA4 Event Tracking
 * Track click events for elements with data-ga4-event attributes.
 */

document.addEventListener("DOMContentLoaded", () => {
  const trackedElements = document.querySelectorAll("[data-ga4-event]");

  trackedElements.forEach((element) => {
    element.addEventListener("click", () => {
      const eventName = element.dataset.ga4Event;
      const eventLabel = element.dataset.ga4Label || "";
      const eventCategory = element.dataset.ga4Category || "Button Click";

      let extraParams = {};
      const paramsRaw = element.dataset.ga4Params;
      if (paramsRaw) {
        try {
          extraParams = JSON.parse(paramsRaw);
        } catch (error) {
          // Invalid JSON in data-ga4-params; ignore extra params.
        }
      }

      const params = {
        event_category: eventCategory,
        event_label: eventLabel,
        ...extraParams,
      };

      if (typeof gtag === "function") {
        gtag("event", eventName, params);
      } else {
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push({
          event: eventName,
          event_category: eventCategory,
          event_label: eventLabel,
          event_action: "click",
          ...extraParams,
        });
      }
    });
  });
});
