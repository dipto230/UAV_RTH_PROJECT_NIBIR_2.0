#include "EnergyModel.h"

double EnergyModel::temperatureCorrection(double energy, double temp)
{
    if(temp < 10)
        return energy * 0.7;

    if(temp > 45)
        return energy * 0.8;

    return energy;
}