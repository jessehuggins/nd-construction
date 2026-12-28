/* Lead-form delivery config.
   Phase 1 (current): email via FormSubmit, including photo attachments.
   Use the hashed FormSubmit alias, not the bare inbox address, in the action URL.
   Phase 2: set mode to "punchbillpro" and fill endpoint + formKey after owner approval.
   Keep email as fallback during the PunchBillPro pilot. */
window.ND_LEAD_FORM = {
  mode: "email",
  email: "ndconstructionaz@gmail.com",
  formsubmitAlias: "dff2f736cae556466f198e70a886eb67",
  formsubmitAction: "https://formsubmit.co/dff2f736cae556466f198e70a886eb67",
  punchbillproEndpoint: "",
  formKey: "",
  thanksPath: "request-estimate/thanks/",
  maxPhotos: 8,
  maxTotalBytes: 9 * 1024 * 1024,
  minFillMs: 2500,
  submitTimeoutMs: 15000
};
