import { mutation } from "./_generated/server";
import { v } from "convex/values";

export const seedCropDatabase = mutation({
  args: {},
  handler: async (ctx) => {
    // Check if data already exists
    const existingCrops = await ctx.db.query("crops").take(1);
    if (existingCrops.length > 0) {
      return "Database already seeded";
    }

    const crops = [
      // Kharif Season - Cereals
      {
        name: "Paddy",
        category: "cereals",
        season: "kharif",
        baseWaterRequirement: 5.0,
        growthStages: [
          { stage: "nursery", durationDays: 25, waterMultiplier: 1.2 },
          { stage: "transplanting", durationDays: 10, waterMultiplier: 1.5 },
          { stage: "tillering", durationDays: 25, waterMultiplier: 1.3 },
          { stage: "panicle_initiation", durationDays: 35, waterMultiplier: 1.4 },
          { stage: "flowering", durationDays: 15, waterMultiplier: 1.6 },
          { stage: "grain_filling", durationDays: 30, waterMultiplier: 1.2 },
          { stage: "maturity", durationDays: 15, waterMultiplier: 0.8 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.9 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.3 },
        ],
        temperatureRange: {
          optimal: { min: 20, max: 35 },
          tolerance: { min: 15, max: 40 },
        },
        humidityRange: {
          optimal: { min: 70, max: 85 },
        },
      },
      {
        name: "Maize",
        category: "cereals",
        season: "kharif",
        baseWaterRequirement: 4.5,
        growthStages: [
          { stage: "germination", durationDays: 7, waterMultiplier: 1.1 },
          { stage: "vegetative", durationDays: 35, waterMultiplier: 1.2 },
          { stage: "tasseling", durationDays: 15, waterMultiplier: 1.5 },
          { stage: "silking", durationDays: 10, waterMultiplier: 1.6 },
          { stage: "grain_filling", durationDays: 40, waterMultiplier: 1.3 },
          { stage: "maturity", durationDays: 15, waterMultiplier: 0.7 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.9 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.2 },
        ],
        temperatureRange: {
          optimal: { min: 21, max: 30 },
          tolerance: { min: 15, max: 35 },
        },
        humidityRange: {
          optimal: { min: 60, max: 75 },
        },
      },
      // Kharif Season - Coarse Cereals
      {
        name: "Finger Millet",
        category: "coarse_cereals",
        season: "kharif",
        baseWaterRequirement: 3.5,
        growthStages: [
          { stage: "germination", durationDays: 5, waterMultiplier: 1.0 },
          { stage: "vegetative", durationDays: 30, waterMultiplier: 1.1 },
          { stage: "tillering", durationDays: 20, waterMultiplier: 1.2 },
          { stage: "flowering", durationDays: 15, waterMultiplier: 1.4 },
          { stage: "grain_filling", durationDays: 30, waterMultiplier: 1.1 },
          { stage: "maturity", durationDays: 15, waterMultiplier: 0.6 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.8 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.1 },
        ],
        temperatureRange: {
          optimal: { min: 20, max: 30 },
          tolerance: { min: 15, max: 35 },
        },
        humidityRange: {
          optimal: { min: 65, max: 80 },
        },
      },
      // Kharif Season - Pulses
      {
        name: "Urd",
        category: "pulses",
        season: "kharif",
        baseWaterRequirement: 3.0,
        growthStages: [
          { stage: "germination", durationDays: 5, waterMultiplier: 1.1 },
          { stage: "vegetative", durationDays: 25, waterMultiplier: 1.0 },
          { stage: "flowering", durationDays: 15, waterMultiplier: 1.3 },
          { stage: "pod_formation", durationDays: 20, waterMultiplier: 1.4 },
          { stage: "pod_filling", durationDays: 15, waterMultiplier: 1.2 },
          { stage: "maturity", durationDays: 10, waterMultiplier: 0.7 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.9 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.1 },
        ],
        temperatureRange: {
          optimal: { min: 25, max: 35 },
          tolerance: { min: 20, max: 40 },
        },
        humidityRange: {
          optimal: { min: 70, max: 85 },
        },
      },
      {
        name: "Rajmah",
        category: "pulses",
        season: "kharif",
        baseWaterRequirement: 3.2,
        growthStages: [
          { stage: "germination", durationDays: 7, waterMultiplier: 1.1 },
          { stage: "vegetative", durationDays: 30, waterMultiplier: 1.0 },
          { stage: "flowering", durationDays: 20, waterMultiplier: 1.3 },
          { stage: "pod_formation", durationDays: 25, waterMultiplier: 1.4 },
          { stage: "pod_filling", durationDays: 20, waterMultiplier: 1.2 },
          { stage: "maturity", durationDays: 15, waterMultiplier: 0.7 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.9 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.1 },
        ],
        temperatureRange: {
          optimal: { min: 18, max: 28 },
          tolerance: { min: 15, max: 32 },
        },
        humidityRange: {
          optimal: { min: 65, max: 80 },
        },
      },
      {
        name: "Ricebean",
        category: "pulses",
        season: "kharif",
        baseWaterRequirement: 2.8,
        growthStages: [
          { stage: "germination", durationDays: 5, waterMultiplier: 1.0 },
          { stage: "vegetative", durationDays: 25, waterMultiplier: 1.0 },
          { stage: "flowering", durationDays: 15, waterMultiplier: 1.2 },
          { stage: "pod_formation", durationDays: 20, waterMultiplier: 1.3 },
          { stage: "pod_filling", durationDays: 15, waterMultiplier: 1.1 },
          { stage: "maturity", durationDays: 10, waterMultiplier: 0.6 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.8 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.1 },
        ],
        temperatureRange: {
          optimal: { min: 22, max: 32 },
          tolerance: { min: 18, max: 38 },
        },
        humidityRange: {
          optimal: { min: 70, max: 85 },
        },
      },
      // Kharif Season - Oilseeds
      {
        name: "Soybean",
        category: "oilseeds",
        season: "kharif",
        baseWaterRequirement: 4.0,
        growthStages: [
          { stage: "germination", durationDays: 7, waterMultiplier: 1.1 },
          { stage: "vegetative", durationDays: 35, waterMultiplier: 1.0 },
          { stage: "flowering", durationDays: 20, waterMultiplier: 1.4 },
          { stage: "pod_formation", durationDays: 25, waterMultiplier: 1.5 },
          { stage: "seed_filling", durationDays: 25, waterMultiplier: 1.3 },
          { stage: "maturity", durationDays: 15, waterMultiplier: 0.7 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.9 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.2 },
        ],
        temperatureRange: {
          optimal: { min: 20, max: 30 },
          tolerance: { min: 15, max: 35 },
        },
        humidityRange: {
          optimal: { min: 65, max: 80 },
        },
      },
      // Rabi Season - Cereals
      {
        name: "Buckwheat",
        category: "cereals",
        season: "rabi",
        baseWaterRequirement: 2.5,
        growthStages: [
          { stage: "germination", durationDays: 5, waterMultiplier: 1.0 },
          { stage: "vegetative", durationDays: 25, waterMultiplier: 0.9 },
          { stage: "flowering", durationDays: 15, waterMultiplier: 1.2 },
          { stage: "grain_filling", durationDays: 20, waterMultiplier: 1.1 },
          { stage: "maturity", durationDays: 10, waterMultiplier: 0.6 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.8 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.1 },
        ],
        temperatureRange: {
          optimal: { min: 15, max: 25 },
          tolerance: { min: 10, max: 30 },
        },
        humidityRange: {
          optimal: { min: 60, max: 75 },
        },
      },
      // Rabi Season - Oilseeds
      {
        name: "Mustard",
        category: "oilseeds",
        season: "rabi",
        baseWaterRequirement: 3.0,
        growthStages: [
          { stage: "germination", durationDays: 7, waterMultiplier: 1.0 },
          { stage: "vegetative", durationDays: 30, waterMultiplier: 0.9 },
          { stage: "flowering", durationDays: 20, waterMultiplier: 1.3 },
          { stage: "pod_formation", durationDays: 25, waterMultiplier: 1.4 },
          { stage: "seed_filling", durationDays: 20, waterMultiplier: 1.2 },
          { stage: "maturity", durationDays: 15, waterMultiplier: 0.7 },
        ],
        soilTypes: [
          { soilType: "clay", waterRetention: 85, adjustmentFactor: 0.9 },
          { soilType: "loam", waterRetention: 70, adjustmentFactor: 1.0 },
          { soilType: "sandy", waterRetention: 45, adjustmentFactor: 1.1 },
        ],
        temperatureRange: {
          optimal: { min: 15, max: 25 },
          tolerance: { min: 10, max: 30 },
        },
        humidityRange: {
          optimal: { min: 60, max: 75 },
        },
      },
    ];

    // Insert all crops
    for (const crop of crops) {
      await ctx.db.insert("crops", crop);
    }

    return `Successfully seeded ${crops.length} crops`;
  },
});
