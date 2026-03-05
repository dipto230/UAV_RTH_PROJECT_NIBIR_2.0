#ifndef RTHDECISION_H
#define RTHDECISION_H

#include "Battery.h"

class RTHDecision
{
public:

    static bool shouldReturnHome(Battery &battery);

    static bool energyFeasible(double usableEnergy,double requiredEnergy);
};

#endif