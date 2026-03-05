#include <cmath>
#include "UAV.h"

UAV::UAV()
{
    current = {100,100};
    home = {0,0};
}

double UAV::distanceToHome()
{
    return sqrt(pow(current.x-home.x,2) + pow(current.y-home.y,2));
}

void UAV::moveTowardsHome(double speed)
{
    current.x -= speed;
    current.y -= speed;
}