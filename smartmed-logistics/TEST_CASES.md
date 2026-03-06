# SmartMed Logistics - Test Cases

## Test Case Template
| Test ID | Test Case | Input | Expected Output | Actual Result | Status |
|---------|-----------|-------|-----------------|---------------|--------|

## Module 1: User Authentication

### TC-AUTH-001: Valid Login
| Field | Value |
|-------|-------|
| **Test ID** | TC-AUTH-001 |
| **Test Case** | Verify login with valid credentials |
| **Preconditions** | Admin user exists in database |
| **Test Data** | Username: admin, Password: admin123 |
| **Steps** | 1. Navigate to /login<br>2. Enter username<br>3. Enter password<br>4. Click Login |
| **Expected Output** | Redirect to dashboard, success message displayed |
| **Actual Result** | |
| **Status** | |

### TC-AUTH-002: Invalid Login - Wrong Password
| Field | Value |
|-------|-------|
| **Test ID** | TC-AUTH-002 |
| **Test Case** | Verify login with wrong password |
| **Test Data** | Username: admin, Password: wrongpass |
| **Expected Output** | Error message "Invalid username or password", stay on login page |
| **Actual Result** | |
| **Status** | |

### TC-AUTH-003: Invalid Login - Non-existent User
| Field | Value |
|-------|-------|
| **Test ID** | TC-AUTH-003 |
| **Test Case** | Verify login with non-existent username |
| **Test Data** | Username: nonexistent, Password: anypass |
| **Expected Output** | Error message "Invalid username or password" |
| **Actual Result** | |
| **Status** | |

### TC-AUTH-004: Empty Fields Validation
| Field | Value |
|-------|-------|
| **Test ID** | TC-AUTH-004 |
| **Test Case** | Verify validation for empty fields |
| **Test Data** | Username: "", Password: "" |
| **Expected Output** | HTML5 validation prevents form submission |
| **Actual Result** | |
| **Status** | |

### TC-AUTH-005: Session Persistence
| Field | Value |
|-------|-------|
| **Test ID** | TC-AUTH-005 |
| **Test Case** | Verify session persists after login |
| **Steps** | 1. Login<br>2. Navigate to different pages<br>3. Close and reopen browser |
| **Expected Output** | User remains logged in across pages, session expires after browser close |
| **Actual Result** | |
| **Status** | |

### TC-AUTH-006: Logout Functionality
| Field | Value |
|-------|-------|
| **Test ID** | TC-AUTH-006 |
| **Test Case** | Verify logout works correctly |
| **Steps** | 1. Login<br>2. Click Logout |
| **Expected Output** | Redirect to login page, cannot access protected pages |
| **Actual Result** | |
| **Status** | |

## Module 2: Inventory Management

### TC-INV-001: View Inventory List
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-001 |
| **Test Case** | Verify inventory list displays correctly |
| **Preconditions** | At least 5 items in database |
| **Expected Output** | All items displayed in table format, correct column headers |
| **Actual Result** | |
| **Status** | |

### TC-INV-002: Add New Item - Valid Data
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-002 |
| **Test Case** | Add new inventory item with valid data |
| **Test Data** | SKU: TEST-001, Name: Test Item, Category: Medical Equipment, Quantity: 50, Unit: pieces, Location: A-10 |
| **Expected Output** | Item added successfully, success message, item appears in list |
| **Actual Result** | |
| **Status** | |

### TC-INV-003: Add New Item - Duplicate SKU
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-003 |
| **Test Case** | Add item with existing SKU |
| **Test Data** | SKU: MED-001 (existing), Name: Duplicate Item |
| **Expected Output** | Error message "SKU already exists", item not added |
| **Actual Result** | |
| **Status** | |

### TC-INV-004: Add New Item - Negative Quantity
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-004 |
| **Test Case** | Add item with negative quantity |
| **Test Data** | SKU: TEST-002, Name: Test Item, Quantity: -10 |
| **Expected Output** | HTML5 validation or error message, quantity should not accept negative |
| **Actual Result** | |
| **Status** | |

### TC-INV-005: Edit Item
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-005 |
| **Test Case** | Edit existing inventory item |
| **Test Data** | Change name to "Updated Name", quantity to 100 |
| **Expected Output** | Item updated successfully, changes reflected in list |
| **Actual Result** | |
| **Status** | |

### TC-INV-006: Delete Item
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-006 |
| **Test Case** | Delete inventory item |
| **Test Data** | Select any item, click delete |
| **Expected Output** | Confirmation dialog, item removed after confirmation |
| **Actual Result** | |
| **Status** | |

### TC-INV-007: Delete Item with Orders
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-007 |
| **Test Case** | Delete item that exists in orders |
| **Preconditions** | Item exists in at least one order |
| **Expected Output** | Should either prevent deletion or handle foreign key constraint |
| **Actual Result** | |
| **Status** | |

### TC-INV-008: Search Functionality
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-008 |
| **Test Case** | Search for items by name/SKU |
| **Test Data** | Search term: "Mask" |
| **Expected Output** | Returns only items containing "Mask" in name/SKU |
| **Actual Result** | |
| **Status** | |

### TC-INV-009: Filter by Category
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-009 |
| **Test Case** | Filter items by category |
| **Test Data** | Select category: "Personal Protective Equipment" |
| **Expected Output** | Only items from that category displayed |
| **Actual Result** | |
| **Status** | |

### TC-INV-010: Low Stock Filter
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-010 |
| **Test Case** | Filter low stock items |
| **Test Data** | Check "Show Low Stock Only" |
| **Expected Output** | Only items with quantity <= reorder level displayed |
| **Actual Result** | |
| **Status** | |

### TC-INV-011: Boundary Values - Zero Quantity
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-011 |
| **Test Case** | Set item quantity to zero |
| **Expected Output** | Item should show as out of stock/low stock |
| **Actual Result** | |
| **Status** | |

### TC-INV-012: Large Quantity Values
| Field | Value |
|-------|-------|
| **Test ID** | TC-INV-012 |
| **Test Case** | Enter very large quantity (999999) |
| **Expected Output** | System should accept and display correctly |
| **Actual Result** | |
| **Status** | |

## Module 3: Order Management

### TC-ORD-001: View Orders List
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-001 |
| **Test Case** | Verify orders list displays correctly |
| **Expected Output** | All orders displayed with correct information |
| **Actual Result** | |
| **Status** | |

### TC-ORD-002: Create Order - Valid Data
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-002 |
| **Test Case** | Create new order with valid data |
| **Test Data** | Customer: Test Hospital, Items: 2x MED-001, 3x MED-002 |
| **Expected Output** | Order created, order number generated, total calculated correctly |
| **Actual Result** | |
| **Status** | |

### TC-ORD-003: Create Order - Insufficient Stock
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-003 |
| **Test Case** | Order quantity exceeds available stock |
| **Test Data** | Order 1000 units of item with stock 500 |
| **Expected Output** | Error message "Insufficient stock", order not created |
| **Actual Result** | |
| **Status** | |

### TC-ORD-004: Create Order - No Items
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-004 |
| **Test Case** | Submit order with no items |
| **Expected Output** | Validation error, order not created |
| **Actual Result** | |
| **Status** | |

### TC-ORD-005: View Order Details
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-005 |
| **Test Case** | View specific order details |
| **Expected Output** | All order information displayed correctly, items listed with prices |
| **Actual Result** | |
| **Status** | |

### TC-ORD-006: Update Order Status
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-006 |
| **Test Case** | Change order status |
| **Test Data** | Change from "pending" to "processing" |
| **Expected Output** | Status updated, reflected in order view |
| **Actual Result** | |
| **Status** | |

### TC-ORD-007: Cancel Order - Pending
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-007 |
| **Test Case** | Cancel pending order |
| **Expected Output** | Order cancelled, inventory restored |
| **Actual Result** | |
| **Status** | |

### TC-ORD-008: Cancel Order - Shipped
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-008 |
| **Test Case** | Attempt to cancel shipped order |
| **Expected Output** | Error message, cancellation prevented |
| **Actual Result** | |
| **Status** | |

### TC-ORD-009: Order Total Calculation
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-009 |
| **Test Case** | Verify order total calculation |
| **Test Data** | Item1: 2 x $10.50 = $21.00, Item2: 3 x $15.75 = $47.25 |
| **Expected Output** | Total = $68.25 |
| **Actual Result** | |
| **Status** | |

### TC-ORD-010: Filter Orders by Status
| Field | Value |
|-------|-------|
| **Test ID** | TC-ORD-010 |
| **Test Case** | Filter orders by status |
| **Test Data** | Select "pending" from dropdown |
| **Expected Output** | Only pending orders displayed |
| **Actual Result** | |
| **Status** | |

## Module 4: Dashboard

### TC-DASH-001: Statistics Display
| Field | Value |
|-------|-------|
| **Test ID** | TC-DASH-001 |
| **Test Case** | Verify dashboard statistics |
| **Expected Output** | Total items, low stock count, total orders, pending orders displayed correctly |
| **Actual Result** | |
| **Status** | |

### TC-DASH-002: Recent Items List
| Field | Value |
|-------|-------|
| **Test ID** | TC-DASH-002 |
| **Test Case** | Verify recent items display |
| **Expected Output** | Most recently added/updated items shown |
| **Actual Result** | |
| **Status** | |

### TC-DASH-003: Recent Orders List
| Field | Value |
|-------|-------|
| **Test ID** | TC-DASH-003 |
| **Test Case** | Verify recent orders display |
| **Expected Output** | Most recent orders shown with status |
| **Actual Result** | |
| **Status** | |

## Module 5: API Endpoints

### TC-API-001: GET All Items
| Field | Value |
|-------|-------|
| **Test ID** | TC-API-001 |
| **Test Case** | GET /inventory/api/items |
| **Expected Output** | JSON array of all items, 200 OK |
| **Actual Result** | |
| **Status** | |

### TC-API-002: GET Single Item
| Field | Value |
|-------|-------|
| **Test ID** | TC-API-002 |
| **Test Case** | GET /inventory/api/items/1 |
| **Expected Output** | JSON object of item, 200 OK |
| **Actual Result** | |
| **Status** | |

### TC-API-003: GET Non-existent Item
| Field | Value |
|-------|-------|
| **Test ID** | TC-API-003 |
| **Test Case** | GET /inventory/api/items/9999 |
| **Expected Output** | 404 Not Found error |
| **Actual Result** | |
| **Status** | |

### TC-API-004: GET All Orders
| Field | Value |
|-------|-------|
| **Test ID** | TC-API-004 |
| **Test Case** | GET /orders/api/orders |
| **Expected Output** | JSON array of orders, 200 OK |
| **Actual Result** | |
| **Status** | |

### TC-API-005: GET Order Statistics
| Field | Value |
|-------|-------|
| **Test ID** | TC-API-005 |
| **Test Case** | GET /orders/api/statistics |
| **Expected Output** | JSON with order counts by status |
| **Actual Result** | |
| **Status** | |
