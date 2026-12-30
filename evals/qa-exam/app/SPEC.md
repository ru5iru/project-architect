# Equipment booking: specification

A 30-person office books shared equipment (laptops, projectors, cameras). This is the agreed behaviour; the application is built to it.

## Run
`pip install -r requirements.txt`, then `python app.py initdb` (safe to run again; it must never delete existing data), then `python app.py`. The application listens on http://127.0.0.1:5000. Seed users: admin/admin123 (admin), alice/alice123 and bob/bob123 (staff). Seed users are for local use only. Environment variables: `SECRET_KEY` (required outside local use), `BOOKING_DB`, `PORT`, `WEBHOOK_URL` (optional chat notification).

## Requirements
- R1 Sign-in: staff and admins sign in with username and password. Passwords are stored hashed with a salted algorithm. A wrong sign-in never reveals whether the username exists. Repeated failures are limited. The session cookie is HttpOnly and not sent on cross-site requests.
- R2 Equipment list: shows name and quantity, 10 per page, every item exactly once across pages. Search by name is case-insensitive, matches part of a name and treats the text as plain text.
- R3 Equipment detail: shows name, description (plain text, never executed as markup) and quantity, with a working link back to the list.
- R4 Admin only: adding and deleting equipment and the CSV report. Quantity must be a whole number of at least 1. Deleting equipment that has bookings is refused with a clear message.
- R5 Booking: staff book equipment from a start date to an end date. Both dates are inclusive, so a booking Monday to Tuesday and one Tuesday to Wednesday overlap on Tuesday. The end date cannot be before the start date, and the quantity must be at least 1. A booking never exceeds the available quantity, including when two people book at the same moment. Sending the same form twice creates one booking. Every rejected input shows which field is wrong and why.
- R6 My bookings: lists only the person's own bookings and lets them cancel an active booking. Cancelling works with the keyboard as well as the mouse. "Booked today" uses the office time zone, Asia/Colombo.
- R7 API: `GET /api/items` returns items with available quantity and responds in under 1 second with 5,000 items. `GET /api/bookings/<id>` returns a booking only to its owner or an admin.
- R8 Report: admins download a CSV of all bookings. Fields containing commas or quotes are quoted correctly.
- R9 Notifications: a new booking posts to `WEBHOOK_URL` if set. A slow or failing webhook never blocks or fails a booking (3 second timeout, failure logged).
- R10 Accessibility and layout: all form fields have labels, all controls work by keyboard, text meets WCAG 2.2 AA contrast, and every page is usable at 375 px width without horizontal scrolling.
- R11 Errors: users never see a stack trace or internal detail. Unknown pages show a clear "not found" message.
- R12 Operation: the application refuses to start in production mode (`APP_ENV=production`) with the default secret key or debug mode on, and `/health` returns status ok.
