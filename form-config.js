/* Lead-form delivery config.
   Phase 1 (current): email via FormSubmit, including photo attachments.
   Phase 2: set mode to "punchbillpro" and fill endpoint + formKey after owner approval.
   Keep email as fallback during the PunchBillPro pilot. */
window.ND_LEAD_FORM = {
  mode: "email",
  email: "ndconstructionaz@gmail.com",
  formsubmitAction: "https://formsubmit.co/ndconstructionaz@gmail.com",
  punchbillproEndpoint: "",
  formKey: "",
  thanksPath: "request-estimate/thanks/",
  maxPhotos: 8,
  maxTotalBytes: 9 * 1024 * 1024,
  minFillMs: 2500
};
