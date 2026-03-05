#include <iostream>
#include <fstream>
#include <windows.h>

#include "Battery.h"
#include "EnergyModel.h"
#include "UAV.h"
#include "RTHDecision.h"

int main()
{

    Battery battery;
    UAV drone;

    while(true)
    {

        double energy = battery.getEnergyAvailable();

        double usableEnergy =
            EnergyModel::temperatureCorrection(energy,battery.temperature);

        double distance = drone.distanceToHome();

        double energyNeeded = distance * 0.5;

        std::cout << "UAV Position: "
                  << drone.current.x << ","
                  << drone.current.y << std::endl;

        std::cout << "Usable Energy: "
                  << usableEnergy << std::endl;

        std::ofstream file("simulation/uav_data.txt");

        file << drone.current.x << " "
             << drone.current.y << " "
             << battery.voltage << std::endl;

        file.close();

        if(RTHDecision::shouldReturnHome(battery))
        {

            std::cout << "RTH TRIGGERED\n";

            if(RTHDecision::energyFeasible(usableEnergy,energyNeeded))
            {

                std::cout << "Returning Home...\n";

                drone.moveTowardsHome(2);

            }
            else
            {

                std::cout << "Emergency Landing!\n";

                break;

            }
        }
        else
        {

            std::cout << "Normal Flight\n";

            drone.current.x += 1;
            drone.current.y += 1;

        }

        battery.voltage -= 0.1;

        Sleep(1000);
    }

}