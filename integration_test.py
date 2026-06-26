from integration.risk_wrapper import predict_risk

print("\n===== NEURODRIVE TEST =====\n")

driver_status = int(
    input("Driver Status (-1,0,1): ")
)

road_status = int(
    input("Road Status (0,1,2): ")
)

gps_status = int(
    input("GPS Status (0,1): ")
)

# Convert road values

if road_status == 2:
    road_status = 1

risk = predict_risk(
    driver_status,
    road_status,
    gps_status
)

print("\n===================")

print("Driver Status :", driver_status)

print("Road Status :", road_status)

print("GPS Status :", gps_status)

print("Risk Level :", risk)

print("===================")