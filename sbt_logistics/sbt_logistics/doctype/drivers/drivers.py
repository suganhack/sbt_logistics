
# Copyright (c) 2026, sugan and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class DRIVERS(Document):

    # begin: auto-generated types
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        aadhar_no: DF.Data | None
        aadhr_photo: DF.Attach | None
        account_no_or_gpay_upi_id: DF.Data | None
        driver_name: DF.Data | None
        pan_card_no: DF.Data | None
        pan_card_photo: DF.Attach | None
        phone_no: DF.Data | None
        photo: DF.Attach | None
        scaner_or_account_book: DF.Attach | None
        truck_no: DF.Data | None
        truck_photo: DF.Attach | None

    # end: auto-generated types

    _DOCTYPE_NAME = "DRIVERS"

    def autoname(self):

        if not self.driver_name:
            frappe.throw("Please enter Driver Name")

        if not self.phone_no:
            frappe.throw("Please enter Phone No")

        if not self.truck_no:
            frappe.throw("Please enter Truck No")

        driver_name = self.driver_name.strip()
        phone_no = self.phone_no.strip()
        truck_no = self.truck_no.strip()

        self.name = f"{driver_name}-{phone_no}-{truck_no}"