# ============================================
# ELECTRICITY DEMAND FORECASTING - R ANALYSIS
# ============================================

# -----------------------------
# Load Dataset
# -----------------------------

data <- read.csv(
  "C:/Users/hp/Desktop/Electricity_Demand_Forecasting/data/processed/cleaned_demand_data.csv"
)

# -----------------------------
# Save Analysis Report to TXT
# -----------------------------

sink("C:/Users/hp/Desktop/Electricity_Demand_Forecasting/reports/r_analysis_output.txt")

cat("=========================================\n")
cat(" ELECTRICITY DEMAND FORECASTING ANALYSIS\n")
cat("=========================================\n\n")

# -----------------------------
# Dataset Preview
# -----------------------------

cat("1. HEAD OF DATASET\n")
cat("-----------------------------------------\n")
print(head(data))

# -----------------------------
# Dataset Summary
# -----------------------------

cat("\n\n2. DATASET SUMMARY\n")
cat("-----------------------------------------\n")
print(summary(data))

# -----------------------------
# Average Demand
# -----------------------------

avg_demand <- mean(data$All_India_Demand)

cat("\n\n3. AVERAGE ELECTRICITY DEMAND\n")
cat("-----------------------------------------\n")
print(avg_demand)

# -----------------------------
# Maximum Demand
# -----------------------------

max_demand <- max(data$All_India_Demand)

cat("\n\n4. MAXIMUM ELECTRICITY DEMAND\n")
cat("-----------------------------------------\n")
print(max_demand)

# -----------------------------
# Minimum Demand
# -----------------------------

min_demand <- min(data$All_India_Demand)

cat("\n\n5. MINIMUM ELECTRICITY DEMAND\n")
cat("-----------------------------------------\n")
print(min_demand)

# Stop saving output
sink()

# ============================================
# VISUALIZATION 1 - ALL INDIA DEMAND
# ============================================

png(
  "C:/Users/hp/Desktop/Electricity_Demand_Forecasting/visuals/all_india_demand_r.png",
  width = 1000,
  height = 600
)

plot(
  data$All_India_Demand,
  type = "l",
  col = "blue",
  lwd = 2,
  main = "All India Electricity Demand",
  xlab = "Time Index",
  ylab = "Demand (MW)"
)

dev.off()

# ============================================
# VISUALIZATION 2 - NORTH REGION DEMAND
# ============================================

png(
  "C:/Users/hp/Desktop/Electricity_Demand_Forecasting/visuals/north_region_demand_r.png",
  width = 1000,
  height = 600
)

plot(
  data$North_Region,
  type = "l",
  col = "darkgreen",
  lwd = 2,
  main = "North Region Electricity Demand",
  xlab = "Time Index",
  ylab = "Demand (MW)"
)

dev.off()

# -----------------------------
# Completion Message
# -----------------------------

cat("=====================================\n")
cat(" R ANALYSIS COMPLETED SUCCESSFULLY!\n")
cat("=====================================\n")
cat("Report saved in: reports/\n")
cat("Plots saved in: visuals/\n")
