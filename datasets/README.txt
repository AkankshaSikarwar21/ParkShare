ParkShare Demo Dataset
======================

Purpose
-------
Synthetic seed data for a Django peer-to-peer parking marketplace demo.
All people, email addresses, phone numbers, transactions, listings and
booking records are fictional. Coordinates are approximate city-centre
points with small random offsets; they are not verified private parking
locations. Do not present these records as live inventory or real payments.

Files
-----
users_demo.csv              40 fictional users
parking_spaces_demo.csv    100 fictional parking listings
bookings_demo.csv          200 fictional bookings
payments_demo.csv          Successful/refunded demo payment records for
                           confirmed/completed bookings only
complaints_demo.csv         30 fictional support complaints

Relationships
-------------
parking_spaces_demo.owner_user_id -> users_demo.user_id
bookings_demo.space_id -> parking_spaces_demo.space_id
bookings_demo.seeker_user_id -> users_demo.user_id
payments_demo.booking_id -> bookings_demo.booking_id
complaints_demo.booking_id -> bookings_demo.booking_id

Suggested use
-------------
1. Keep a backup of your current SQLite database.
2. Compare these CSV column names with your Django model fields.
3. Import using a Django management command or a one-off script that uses
   update_or_create/get_or_create and maps CSV columns to your model fields.
4. Treat payment records as test data only; do not connect them to a real
   payment gateway or use them for financial reporting.

The CSVs are generic and are not guaranteed to match your current model
field names exactly. Review parking/models.py, bookings/models.py,
payments/models.py and accounts/models.py before importing.
