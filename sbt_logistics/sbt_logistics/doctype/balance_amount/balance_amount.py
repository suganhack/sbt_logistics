# Copyright (c) 2026, sugan and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt


class balanceamount(Document):

    # begin: auto-generated types
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        advance_payment: DF.Currency
        balance_amount: DF.Currency
        driver: DF.Link | None
        logistic: DF.Link | None
        pod_reseved: DF.Attach | None
        sbt_booking_lod: DF.Link | None
        sbt_booking_payment: DF.Currency
        to: DF.Link | None
        truck_type: DF.Link | None
    # end: auto-generated types

    _DOCTYPE_NAME = "balance amount"

    def autoname(self):
        if not self.driver:
            frappe.throw("Please select Driver")

        self.name = f"BAC-{self.driver}"

    def validate(self):
        payment = flt(self.sbt_booking_payment)
        advance = flt(self.advance_payment)

        self.balance_amount = payment - advance