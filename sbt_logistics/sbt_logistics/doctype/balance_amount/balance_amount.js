// Copyright (c) 2026, sugan and contributors
// For license information, please see license.txt

frappe.ui.form.on("balance amount", {
	sbt_booking_payment(frm) {
		frm.events.calculate_balance(frm);
	},

	advance_payment(frm) {
		frm.events.calculate_balance(frm);
	},

	calculate_balance(frm) {
		const payment = flt(frm.doc.sbt_booking_payment);
		const advance = flt(frm.doc.advance_payment);

		frm.set_value("balance_amount", payment - advance);
	},
});