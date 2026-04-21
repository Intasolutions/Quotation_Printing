# 🚀 Dynamic CPQ Engine - Full API Reference (Phase 1)

Professional, multi-tenant quoting & estimation engine.

---

## 🔐 1. Authentication (App: `authentication`)
**Base Path:** `/api/v1/auth/`

### Login
`POST login/`
*   **Request Keys:** `username`, `password`
*   **Response Keys:** `access`, `refresh`

### Refresh Token
`POST refresh/`
*   **Request Keys:** `refresh`
*   **Response Keys:** `access`

### Current User Profile (Who am I?)
`GET me/` (Requires Token)
*   **Response Keys:** `id`, `username`, `email`, `role`, `tenant_id`
*   **Purpose:** Use this on the frontend dashboard to show the user's name and restrict UI features based on `role`.

---

## 🏢 2. Tenants (App: `tenants`)
**Base Path:** `/api/v1/tenants/`

| Key | Type | Description |
| :--- | :--- | :--- |
| `tenant_id` | UUID | Primary Key (Read-only) |
| `company_name` | String | Name of the Shop |
| `global_wastage_percentage` | Decimal | Default wastage multiplier (e.g. 1.15) |
| `measurement_system` | Enum | `IMPERIAL` or `METRIC` |

---

## 💎 3. Base Materials (App: `base_materials`)
**Base Path:** `/api/v1/base-materials/`

| Key | Type | Description |
| :--- | :--- | :--- |
| `material_id` | UUID | Primary Key |
| `tenant` | UUID | ID of the linked Tenant |
| `name` | String | e.g., "1/2 inch Clear Tempered" |
| `cost_per_sqft` | Decimal | Base price per square foot |
| `min_sqft_charge` | Decimal | Minimum sqft to bill (e.g. 3.00) |

---

## 🛠️ 4. Modifiers (Apps: `linear_modifiers`, `unit_modifiers`)

### Linear Modifiers (Perimeter Logic)
**Base Path:** `/api/v1/linear-modifiers/`
*   `modifier_id`: UUID
*   `tenant`: UUID
*   `name`: String (e.g., "Flat Polish")
*   `cost_per_linear_unit`: Decimal

### Unit Modifiers (Add-on Logic)
**Base Path:** `/api/v1/unit-modifiers/`
*   `modifier_id`: UUID
*   `tenant`: UUID
*   `name`: String (e.g., "Standard Hinge")
*   `unit_price`: Decimal
*   `image_url`: String (URL to asset)

---

## 📋 5. Quotes & line Items (App: `quotes`)

### Quote (Master Record)
**Base Path:** `/api/v1/quotes/`

| Key | Type | Description |
| :--- | :--- | :--- |
| `quote_id` | UUID | Primary Key |
| `tenant` | UUID | Linked Shop |
| `client_name` | String | Customer Name |
| `client_email` | String | Customer Email |
| `status` | Enum | `DRAFT`, `SENT`, `VIEWED`, `ACCEPTED`, `REJECTED` |
| `grand_total` | Decimal | Calculated Sum (Read-only) |
| `public_link_hash` | String | Unique hash for public view (Read-only) |
| `line_items` | Array | Nested list of line items |

### Quote Line Item (The Configuration)
**Base Path:** `/api/v1/quotes/items/`

| Key | Type | Description |
| :--- | :--- | :--- |
| `line_item_id` | UUID | Primary Key |
| `quote` | UUID | Parent Quote ID |
| `dim_x` | Decimal | Width/Length |
| `dim_y` | Decimal | Height/Breadth |
| `base_material` | UUID | Reference to Base material |
| `linear_modifier` | UUID | Reference to Linear modifier |
| `unit_modifiers` | Array(UUID)| M2M list of Unit modifiers |
| `calculated_price` | Decimal | Auto-calculated total (Read-only) |

---

## 🌍 6. Client Proposal View (Public)
**No Token Required**

*   **View Quote:** `GET quotes/public/<hash>/`
    *   Returns the full Quote JSON including line items.
*   **Accept Quote:** `POST quotes/public/<hash>/accept`
    *   Updates status to `ACCEPTED` and notifies the shop owner.

---

## 🧮 7. The Math Engine (Developer Note)
The frontend **MUST NOT** calculate prices. Always rely on the backend. Here is the order of operations the backend performs on `save()`:

1.  **Area Calculation:** `(dim_x * dim_y) / 144` (Convert to SqFt).
2.  **Perimeter Calculation:** `(dim_x + dim_y) * 2` (Linear units).
3.  **Wastage & Minimums:** Applies `tenant.global_wastage_percentage` and checks `material.min_sqft_charge`.
4.  **Totaling:** Sums Base Material Cost + Linear Modifier Cost + Unit Modifier (Hardware) Costs.

---

## 🖼️ 8. Static & Media Assets
*   **Hardware Images:** The `image_url` field provides a path to the asset.
*   **Admin Panel:** Access at `/admin/` to manage raw materials and user accounts.
