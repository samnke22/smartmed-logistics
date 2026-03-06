# SmartMed Logistics - Bug Log

## Bug Tracking Template
| Bug ID | Date Found | Module | Description | Steps to Reproduce | Severity | Status | Fixed By | Notes |
|--------|------------|--------|-------------|---------------------|----------|--------|----------|-------|

## Bug #001: Login Error Message Not Specific
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-001 |
| **Date Found** | 2024-01-15 |
| **Found By** | Tester |
| **Module** | Authentication |
| **Description** | Login error message "Invalid username or password" doesn't specify which field is wrong |
| **Steps to Reproduce** | 1. Go to login page<br>2. Enter wrong password<br>3. Click Login |
| **Expected Behavior** | Should indicate if username doesn't exist or password is wrong |
| **Actual Behavior** | Generic error message only |
| **Severity** | Low |
| **Status** | Resolved |
| **Fix** | Modified auth_routes.py to check user existence first |
| **Screenshot** | ![Login Error](screenshots/bug-001.png) |

## Bug #002: Negative Quantity Allowed in Add Item Form
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-002 |
| **Date Found** | 2024-01-15 |
| **Found By** | Tester |
| **Module** | Inventory |
| **Description** | User can enter negative numbers in quantity field |
| **Steps to Reproduce** | 1. Go to Add Item<br>2. Enter -10 in quantity<br>3. Submit form |
| **Expected Behavior** | Should prevent negative quantities |
| **Actual Behavior** | Negative quantity saved to database |
| **Severity** | High |
| **Status** | Resolved |
| **Fix** | Added min="0" attribute and server-side validation |
| **Screenshot** | ![Negative Quantity](screenshots/bug-002.png) |

## Bug #003: Order Total Not Updating When Removing Items
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-003 |
| **Date Found** | 2024-01-15 |
| **Found By** | Tester |
| **Module** | Orders |
| **Description** | When creating order and removing an item, total doesn't update |
| **Steps to Reproduce** | 1. Go to Create Order<br>2. Add 2 items<br>3. Remove 1 item<br>4. Check total |
| **Expected Behavior** | Total should recalculate after item removal |
| **Actual Behavior** | Total remains same, includes removed item |
| **Severity** | Medium |
| **Status** | Resolved |
| **Fix** | Updated JavaScript to recalculate on item removal |
| **Screenshot** | ![Order Total Bug](screenshots/bug-003.png) |

## Bug #004: Duplicate SKU Error Not User-Friendly
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-004 |
| **Date Found** | 2024-01-15 |
| **Found By** | Tester |
| **Module** | Inventory |
| **Description** | When adding duplicate SKU, error is just text "SKU already exists" without styling |
| **Steps to Reproduce** | 1. Add item with existing SKU<br>2. Submit |
| **Expected Behavior** | Should show styled flash message |
| **Actual Behavior** | Plain text error, no styling |
| **Severity** | Low |
| **Status** | Resolved |
| **Fix** | Added flash message with danger category |
| **Screenshot** | ![SKU Error](screenshots/bug-004.png) |

## Bug #005: Order Status Shows as Text Instead of Badge
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-005 |
| **Date Found** | 2024-01-15 |
| **Found By** | Tester |
| **Module** | Orders |
| **Description** | Order status in list view shows as plain text, not colored badge |
| **Steps to Reproduce** | 1. Go to Orders list |
| **Expected Behavior** | Status should be colored badge (pending=yellow, processing=blue, etc.) |
| **Actual Behavior** | Shows as black text only |
| **Severity** | Low |
| **Status** | Resolved |
| **Fix** | Added Bootstrap badge classes based on status |
| **Screenshot** | ![Status Badge](screenshots/bug-005.png) |

## Bug #006: Can Delete Item That Has Orders
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-006 |
| **Date Found** | 2024-01-16 |
| **Found By** | Tester |
| **Module** | Inventory |
| **Description** | User can delete inventory item that is referenced in orders |
| **Steps to Reproduce** | 1. Find item used in order<br>2. Delete item |
| **Expected Behavior** | Should prevent deletion or handle foreign key |
| **Actual Behavior** | Database integrity error occurs |
| **Severity** | Critical |
| **Status** | Resolved |
| **Fix** | Added check for existing order items before deletion |
| **Screenshot** | ![Delete Error](screenshots/bug-006.png) |

## Bug #007: Search Not Case Insensitive
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-007 |
| **Date Found** | 2024-01-16 |
| **Found By** | Tester |
| **Module** | Inventory |
| **Description** | Search only works with exact case matching |
| **Steps to Reproduce** | 1. Search "mask" (lowercase)<br>2. Search "MASK" (uppercase) |
| **Expected Behavior** | Both searches should return same results |
| **Actual Behavior** | Only case-sensitive matches return |
| **Severity** | Medium |
| **Status** | Resolved |
| **Fix** | Used `ilike` instead of `contains` in query |
| **Screenshot** | ![Search Bug](screenshots/bug-007.png) |

## Bug #008: Empty Form Submission
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-008 |
| **Date Found** | 2024-01-16 |
| **Found By** | Tester |
| **Module** | Inventory |
| **Description** | Can submit add item form with empty required fields using browser console |
| **Steps to Reproduce** | 1. Remove required attributes via console<br>2. Submit empty form |
| **Expected Behavior** | Server-side validation should catch empty fields |
| **Actual Behavior** | Empty records created in database |
| **Severity** | High |
| **Status** | Resolved |
| **Fix** | Added server-side validation for all required fields |
| **Screenshot** | ![Empty Form](screenshots/bug-008.png) |

## Bug #009: Order Total Not Saving Correctly
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-009 |
| **Date Found** | 2024-01-16 |
| **Found By** | Tester |
| **Module** | Orders |
| **Description** | Order total in database doesn't match calculated total |
| **Steps to Reproduce** | 1. Create order with multiple items<br>2. Check database |
| **Expected Behavior** | Database total should match calculated total |
| **Actual Behavior** | Total is 0.0 in database |
| **Severity** | Critical |
| **Status** | Resolved |
| **Fix** | Added calculate_total() call before commit |
| **Screenshot** | ![Order Total](screenshots/bug-009.png) |

## Bug #010: Logout Doesn't Redirect Properly
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-010 |
| **Date Found** | 2024-01-16 |
| **Found By** | Tester |
| **Module** | Authentication |
| **Description** | After logout, user can still access protected pages by using back button |
| **Steps to Reproduce** | 1. Login<br>2. Logout<br>3. Click browser back button |
| **Expected Behavior** | Should redirect to login |
| **Actual Behavior** | Cached page shows briefly |
| **Severity** | Medium |
| **Status** | Resolved |
| **Fix** | Added cache-control headers and @login_required to all routes |
| **Screenshot** | ![Logout Bug](screenshots/bug-010.png) |

## Bug Summary
| Severity | Count | Status |
|----------|-------|--------|
| Critical | 2 | Resolved |
| High | 2 | Resolved |
| Medium | 3 | Resolved |
| Low | 3 | Resolved |
| **Total** | **10** | **100% Resolved** |
