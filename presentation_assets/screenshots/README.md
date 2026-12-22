# ESTT Reservation Presentation Screenshots

All images were captured from the running ESTT Reservation web application at a browser viewport of 1440 × 900 pixels. The PNG files show the real interface and real application state.

## Screenshot index

| Filename | What it shows | Intended presentation slide | Status |
|---|---|---|---|
| `01_dashboard.png` | Initial dashboard, main navigation, four room catalogue cards, zero pending reservations, zero confirmed reservations, and the recent-reservation empty state. | Project overview or dashboard demonstration | Successfully captured and visually inspected |
| `02_room_catalogue.png` | Complete room catalogue: B12, A03, LAB1, and C05, including room types, capacities, and equipment. | Functionality: room catalogue | Successfully captured and visually inspected |
| `03_reservation_form.png` | Complete unsubmitted reservation form showing Étudiant B, Salle B12, 23/12/2026, 10:00–11:00, and a realistic demonstration motif. | Reservation workflow | Successfully captured and visually inspected |
| `04_pending_reservation.png` | Reservation list containing the newly created reservation with status `En attente` and Confirm/Reject actions. | Reservation creation and approval workflow | Successfully captured |
| `05_conflict_detection.png` | Actual reservation form after submitting an overlapping B12 request; the application displays `Cette salle est déjà réservée sur ce créneau.` | Conflict detection and business rules | Successfully captured and visually inspected |
| `06_confirmed_reservation.png` | Reservation list showing the original Salle B12 reservation with status `Confirmée` and its cancellation action. | Status management | Successfully captured |
| `07_notifications.png` | Notifications containing the creation and confirmation messages for Étudiant B, with dates and `Non lue` status. | Notifications and system feedback | Successfully captured and visually inspected |
| `08_dashboard_after_reservation.png` | Dashboard after confirmation: four rooms, zero pending reservations, one confirmed reservation, and the confirmed reservation in Recent Reservations. | Final demonstrated state | Successfully captured and visually inspected |

## Capture details

- Format: PNG
- Requested viewport: 1440 × 900 pixels
- Browser interaction: Real Playwright browser automation
- Sample requester: Étudiant B
- Demonstration room: Salle B12
- Demonstration date: 23/12/2026
- Demonstration time: 10:00–11:00
- Application server: Flask

## Limitations

No optional rejection or cancellation screenshots were created because the primary eight required states were sufficient for the presentation. The screenshots reflect the application’s in-memory demonstration state and the Flask server should be restarted before a live presentation to restore the initial data.
