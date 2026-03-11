#ifndef BATTERY_H
#define BATTERY_H

class Battery {
public:
    double voltage;
    double current;
    double temperature;

    Battery();

    double getEnergyAvailable();
};

#endif