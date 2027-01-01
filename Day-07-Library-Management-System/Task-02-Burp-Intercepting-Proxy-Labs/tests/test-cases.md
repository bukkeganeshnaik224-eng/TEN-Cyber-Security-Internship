# Test Cases – Burp Proxy

Run only against your local authorised Library Management System with dummy data.

| ID | Test | Input | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC-01 | Normal request baseline | Valid dummy record ID | Expected record/response returned | Not run | Not run |
| TC-02 | Empty parameter | Empty value | Safe validation response | Not run | Not run |
| TC-03 | Oversized parameter | Long dummy string | Rejected or safely bounded | Not run | Not run |
| TC-04 | Wrong-type parameter | Text where integer expected | Safe 4xx validation response | Not run | Not run |
| TC-05 | Unauthorised record access | Another dummy user's record ID | Access denied without data leakage | Not run | Not run |
| TC-06 | Invalid record identifier | Non-existent dummy ID | Safe not-found response | Not run | Not run |

Do not change a test to Passed until you have run it and recorded evidence.
