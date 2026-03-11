#include "RTHDecision.h"

bool RTHDecision::shouldReturnHome(Battery &battery)
{
    double cellVoltage = battery.voltage / 4.0;

    // Voltage condition
    if(cellVoltage <= 3.3 && cellVoltage > 3.0)
        return true;

    // Temperature condition
    if(battery.temperature >= 44 && battery.temperature <= 51)
        return true;

    return false;
}

bool RTHDecision::emergencyLanding(Battery &battery)
{
    double cellVoltage = battery.voltage / 4.0;

    if(cellVoltage <= 3.0)
        return true;

    if(battery.temperature > 51)
        return true;

    return false;
}

bool RTHDecision::energyFeasible(double usableEnergy,double requiredEnergy)
{
    return usableEnergy >= requiredEnergy;
}