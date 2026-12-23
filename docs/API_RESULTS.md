# API check results, 23 December 2026, 11:13 IST

Output of python3 scripts/api_check.py. Replies are in docs/api-samples/.

| Check | Expected | Actual | Result | Time |
|---|---|---|---|---|
| verify_ok                          | 200 verified=true                                | 200 verified=true                                | PASS |   317 ms |
| verify_wrong_pin                   | 200 verified=false                               | 200 verified=false                               | PASS |   193 ms |
| verify_unknown                     | 404 error="CUSTOMER_NOT_FOUND"                   | 404 error="CUSTOMER_NOT_FOUND"                   | PASS |   193 ms |
| verify_server_error                | 500 error="UPSTREAM_ERROR"                       | 500 error="UPSTREAM_ERROR"                       | PASS |   192 ms |
| verify_slow                        | 200 verified=true                                | 200 verified=true                                | PASS |  4696 ms |
| order_482301                       | 200 status="delivered"                           | 200 status="delivered"                           | PASS |   196 ms |
| order_482304                       | 200 status="in_transit"                          | 200 status="in_transit"                          | PASS |   204 ms |
| order_482307                       | 200 status="cancelled"                           | 200 status="cancelled"                           | PASS |   197 ms |
| order_999999                       | 404 error="ORDER_NOT_FOUND"                      | 404 error="ORDER_NOT_FOUND"                      | PASS |   191 ms |
| order_no_prefix                    | 200 order_id="BOAT-482301"                       | 200 order_id="BOAT-482301"                       | PASS |   184 ms |
| warranty_482301_no_sound           | 200 eligible=true                                | 200 eligible=true                                | PASS |   190 ms |
| warranty_482302_not_charging       | 200 eligible=false reason="warranty_expired"     | 200 eligible=false reason="warranty_expired"     | PASS |   193 ms |
| warranty_482303_water_damage       | 200 eligible=false reason="not_covered"          | 200 eligible=false reason="not_covered"          | PASS |   198 ms |
| warranty_482303_physical_damage    | 200 eligible=false reason="not_covered"          | 200 eligible=false reason="not_covered"          | PASS |   267 ms |
| warranty_482304_no_sound           | 200 eligible=false reason="not_delivered"        | 200 eligible=false reason="not_delivered"        | PASS |   230 ms |
| warranty_482305_no_sound           | 409 error="REPLACEMENT_EXISTS"                   | 409 error="REPLACEMENT_EXISTS"                   | PASS |   190 ms |
| warranty_482306_bluetooth_pairing  | 200 eligible=true                                | 200 eligible=true                                | PASS |   192 ms |
| warranty_482301_screen_flicker     | 422 error="BAD_REQUEST" field="issue"            | 422 error="BAD_REQUEST" field="issue"            | PASS |   207 ms |
| slots_560102                       | 200 serviceable=true                             | 200 serviceable=true                             | PASS |   191 ms |
| slots_799001                       | 200 serviceable=false slots=[]                   | 200 serviceable=false slots=[]                   | PASS |   191 ms |
| orders_without_key                 | 401 error="UNAUTHORIZED"                         | 401 error="UNAUTHORIZED"                         | PASS |   210 ms |
| ticket_with_order_id               | 200 created=true                                 | 200 created=true                                 | PASS |   193 ms |
| ticket_without_order_id            | 200 created=true                                 | 200 created=true                                 | PASS |   203 ms |
| ticket_empty_order_id              | 200 created=true                                 | 200 created=true                                 | PASS |   212 ms |
| ticket_placeholder_order_id        | 200 order_id=null                                | 200 order_id=null                                | PASS |   261 ms |
| ticket_null_text_order_id          | 200 order_id=null                                | 200 order_id=null                                | PASS |   190 ms |
| ticket_bad_reason                  | 422 error="BAD_REQUEST" field="reason"           | 422 error="BAD_REQUEST" field="reason"           | PASS |   196 ms |
| book_probe_482308_first            | 200 created=true                                 | 200 created=true                                 | PASS |   194 ms |
| book_probe_482308_second           | 200 created=true                                 | 200 created=true                                 | PASS |   191 ms |
| book_482301_24_morning             | 200 created=true                                 | 200 created=true                                 | PASS |   192 ms |
| book_482301_26_morning             | 409 error="SLOT_NOT_AVAILABLE"                   | 409 error="SLOT_NOT_AVAILABLE"                   | PASS |   191 ms |
| book_482302                        | 409 error="NOT_ELIGIBLE"                         | 409 error="NOT_ELIGIBLE"                         | PASS |   212 ms |
| book_482305                        | 409 error="REPLACEMENT_EXISTS"                   | 409 error="REPLACEMENT_EXISTS"                   | PASS |   202 ms |
| book_482306                        | 409 error="PICKUP_NOT_AVAILABLE"                 | 409 error="PICKUP_NOT_AVAILABLE"                 | PASS |   193 ms |

34 checks, 0 failed []
