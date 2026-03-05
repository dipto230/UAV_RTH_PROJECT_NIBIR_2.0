#include "Battery.h"

Battery::Battery()
{
    voltage = 16.8;
    current = 5.0;
    temperature = 30.0;
}

double Battery::getEnergyAvailable()
{
    return voltage * current;
}