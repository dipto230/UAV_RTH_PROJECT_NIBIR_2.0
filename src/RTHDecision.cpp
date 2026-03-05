#include "RTHDecision.h"

bool RTHDecision::shouldReturnHome(Battery &battery)
{
    if(battery.voltage < 14.5)
        return true;

    return false;
}

bool RTHDecision::energyFeasible(double usableEnergy,double requiredEnergy)
{
    return usableEnergy >= requiredEnergy;
}