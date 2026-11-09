t_MaxS = 45 * 60;
r_MaxM = 40 * 1000;
v_Min = r_MaxM/t_MaxS
drone_dir = [1,0];

wind_dir = [-1,.5];
wind_speed = [0.4:0.1:7]
wind_velocities = {};
for i = 0.4:0.1:7
    wind_velocities = i * wind_dir;
end
wind_velocities