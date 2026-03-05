#ifndef UAV_H
#define UAV_H

struct Position
{
    double x;
    double y;
};

class UAV
{
public:

    Position current;
    Position home;

    UAV();

    double distanceToHome();

    void moveTowardsHome(double speed);
};

#endif