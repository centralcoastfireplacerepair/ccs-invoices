// The address of the Google Apps Script web app (nic@centralcoastservice.com, deployed 12.15.26).
// startDate: jobs before this day have paper invoices, so the app ignores them.
// reset: one-time go-live reset on each device (clears practice invoices, sets the next invoice number).
window.CCS_CONFIG={
  apiUrl:'https://script.google.com/macros/s/AKfycbzSLMT2iHqcH0kDQvoWhz83nEXcs2bwjloRm7T9IFjDfV315njPl-NNHW60qC_4ScIKrQ/exec',
  startDate:'2026-12-16',
  numberStart:'2026-12-28', // from this date on, invoice numbers come from the office sheet in date order (Invoice Numbers tab)
  travelFee:25, // added automatically when the appointment title has ✈️ (Square item "Travel Fee")
  skip:[10274,10275,10280], // used by Taci: 10274 ICA + 10275 AAK9 (consulting, 12.17.26), 10280 Woodstove & Sun (12.22.26); Nic's app jumps over them
  reset:{id:'golive-2026-12-16b',next:10269}
};
