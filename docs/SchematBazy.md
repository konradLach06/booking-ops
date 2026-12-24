# Database Schema (PostgreSQL)

## 1. `users` (Model: `User`)
- `id`: Integer / UUID (Primary Key)
- `first_name`: String
- `last_name`: String
- `email`: String (Unique, Not Null)
- `phone`: String (Nullable)
- `hashed_password`: String (Not Null)
- `role`: Enum (`ADMIN`, `OWNER`, `CLEANER`)
- `property_id`: Foreign Key -> `properties.id` (Nullable - set after onboarding)

## 2. `properties` (Model: `Property`)
- `id`: Integer / UUID (Primary Key)
- `name`: String (Not Null)
- `created_at`: DateTime

## 3. `units` (Model: `Unit`)
- `id`: Integer / UUID (Primary Key)
- `name`: String (Not Null)
- `max_guests`: Integer (Not Null)
- `cleanliness_status`: Enum (`CLEAN`, `DIRTY`) - default: `CLEAN`
- `base_price`: Numeric(10, 2) (Not Null)
- `property_id`: Foreign Key -> `properties.id` (Not Null)

## 4. `bookings` (Model: `Booking`)
- `id`: Integer / UUID (Primary Key)
- `type`: Enum (`GUEST`, `BLOCKED`) - default: `GUEST`
- `status`: Enum (`CONFIRMED`, `CANCELLED`) - default: `CONFIRMED`
- `check_in_date`: Date (Not Null)
- `check_out_date`: Date (Not Null)
- `guest_first_name`: String (Nullable - empty for BLOCKED)
- `guest_last_name`: String (Nullable)
- `guest_phone`: String (Nullable)
- `guest_email`: String (Nullable)
- `total_price`: Numeric(10, 2) (Nullable)
- `unit_id`: Foreign Key -> `units.id` (Not Null)
- `created_at`: DateTime

## 5. `seasonal_rates` (Model: `SeasonalRate`)
- `id`: Integer / UUID (Primary Key)
- `start_date`: Date (Not Null)
- `end_date`: Date (Not Null)
- `price_per_night`: Numeric(10, 2) (Not Null)
- `unit_id`: Foreign Key -> `units.id` (Not Null)

## 6. `issues` (Model: `Issue`)
- `id`: Integer / UUID (Primary Key)
- `description`: Text (Not Null)
- `status`: Enum (`OPEN`, `IN_PROGRESS`, `RESOLVED`) - default: `OPEN`
- `property_id`: Foreign Key -> `properties.id` (Not Null)
- `unit_id`: Foreign Key -> `units.id` (Nullable)
- `reported_by_id`: Foreign Key -> `users.id` (Not Null)
- `created_at`: DateTime

## 7. `cleaning_tasks` (Model: `CleaningTask`)
- `id`: Integer / UUID (Primary Key)
- `description`: String (Not Null)
- `status`: Enum (`PENDING`, `COMPLETED`, `CANCELLED`) - default: `PENDING`
- `scheduled_date`: Date (Not Null)
- `property_id`: Foreign Key -> `properties.id` (Not Null)
- `unit_id`: Foreign Key -> `units.id` (Nullable)
- `assigned_to_id`: Foreign Key -> `users.id` (Nullable)
- `booking_id`: Foreign Key -> `bookings.id` (Nullable)

---

## Relationships Summary
- `properties.id` 1:N `users.property_id`
- `properties.id` 1:N `units.property_id`
- `properties.id` 1:N `issues.property_id`
- `properties.id` 1:N `cleaning_tasks.property_id`
- `units.id` 1:N `bookings.unit_id`
- `units.id` 1:N `seasonal_rates.unit_id`
- `units.id` 1:N `issues.unit_id`
- `units.id` 1:N `cleaning_tasks.unit_id`
- `users.id` 1:N `issues.reported_by_id`
- `users.id` 1:N `cleaning_tasks.assigned_to_id`
- `bookings.id` 1:1 `cleaning_tasks.booking_id`




