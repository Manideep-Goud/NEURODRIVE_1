from integration.risk_wrapper import predict_risk

driver_status = 1
road_status = 1
gps_status = 1

risk = predict_risk(
    driver_status,
    road_status,
    gps_status
)

print("\nRisk Level =", risk)