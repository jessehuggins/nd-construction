/* Lead-form delivery config.
   Phase 1 (current): email via GForms, including photo attachments.
   FormSubmit was returning 521/timeouts, so delivery uses GForms.
   Use the hashed alias after the live form is activated.
   Phase 2: set mode to "punchbillpro" and fill endpoint + formKey after owner approval.
   Keep email as fallback during the PunchBillPro pilot. */
window.ND_LEAD_FORM = {
  mode: "email",
  provider: "gforms",
  email: "ndconstructionaz@gmail.com",
  formsubmitAlias: "ehcc76f00f98vjy826awsdyc",
  formsubmitAction: "https://gforms.org/ndconstructionaz@gmail.com",
  punchbillproEndpoint: "",
  formKey: "",
  thanksPath: "request-estimate/thanks/",
  maxPhotos: 8,
  maxTotalBytes: 9 * 1024 * 1024,
  minFillMs: 2500,
  submitTimeoutMs: 15000
};
