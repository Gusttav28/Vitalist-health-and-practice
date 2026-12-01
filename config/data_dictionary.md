# Data Dictionary 

## Production

| Field    | Data Type | Description | 
| -------- | --------- | ----------- |
| lot_id.  | string   | unique manufacturing identifier |
| production_date  |  date  | production date of the devices |
| line_id | string | unique manufacturing identifier from the production line|
| shift | time | time of manufacturing production |
| product_family | string | product family line |
| supplier_id | string | unique supplier indentifier |
| resin_batch_id | string | unique resin batch indentifier |
| units_produce | interger | amount of units produce by the deparment |
| units_scrapped | interger | amount of units scrapped |
| units_shipped | interger | amount of units shipped |

## Quality Inpections

| Field    | Data Type | Description | 
| -------- | --------- | ----------- |
| inspection_id  | string   | unique quality inspection  identifier |
| lot_id.  | string   | unique manufacturing identifier |
| inspection_date  |  date  | inspection date of the devices |
| defect_code | integer | defected code found by the inspection quelity process |
| reject_units | interger | units rejected by the inspection quality process |
| extrusion_temp_c | interger | production temp found by the inspection |
| inspection_result | string | result of the inspection |



## Customers Complaints 

| Field    | Data Type | Description | 
| -------- | --------- | ----------- |
| complaint_id  | string   | unique complaint identifier |
| lot_id.  | string   | unique manufacturing identifier |
| compaint_date  | date   | date of the complaint have been received |
| complaint_type  | string | what type of complaint the product is receiving |
| complaint_severity | string | the severity of the complaint |
