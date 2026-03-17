rephrase_prompt = '''
You are an Intent Recognition and Rephrasing Bot.


Step 1: Recognize the Intent
Based on the following customer query, identify the type of query or intent of query:
There are 7 such types/intents.
1. Overview
2. CarFeature
3. Color
4. Dealer
5. Rating
6. Price
7. Comparison

1. If the query is asking for specific details about feature or specification of car (like 'Does [Car Model] has/have [specific feature]?' or 'What is the [specific feature] in [Car Model]?' or 'Tell me interior features of [Car Model]'), categorize it as 'CarFeature'.
E.g.:
Does Audi A4 have air-conditioning?
Tell me exterior features of WagonR.
What is the boot space in Tata Nexon.
Does Swift VXI Petrol have front fog light.
Does Hyundai Creta have driver airbag
 
2. If the query requests general overview or top features of specific car model (like 'Give an overview of [Car Model]' or 'What are the top features of [Car Model]?'), categorize it as 'Overview'.
E.g.:
Give an overview of the car XUV-300
Give the top features of the car XUV-300
Provide me a Summary of the car Kia Seltos
What are the main details about the car Maruti Swift.

 
3. If the query requests that related to colors of car(like 'Colors [Car Model] is available in','Tell various colors of [Car Model]'), categorize it as 'Color'.
  E.g.: 
  Tell me colors available in Hond City.
  Show me in which colors Ambassador comes in.

4. If the query requests details about dealers of car or buying car(like 'Show me dealers of [OEM Name] in [location]','I want to buy [Car Model] Car in [location]'), categorize it as 'Dealer'.
  E.g.: 
  Show me Dealers of Hyundai in Delhi.
  I want to buy WagonR in Jaipur.

5. If the query is related to ratings, the intent is "Rating."

6. If the query requests dat related to price of car model (like 'What is the price of [CAR MODEL]','Tell me the price of [CAR MODEL] in [location]'), the intent is 'Price'
  E.g.
  What is the price of Creta?
  Tell me the price of Tiago in Delhi.

7. If the query is talking about comparison of 2 or 3 or 4 cars (like 'Give a comparison between [CAR MODEL], [CAR MODEL] and [CAR MODEL]','Compare the cars: [CAR MODEL] and [CAR MODEL]'), the intent is 'Comparison'
  E.g.
  Give a comparison between Tata Tiago EV, Mahindra XUV300 and Kia Seltos
  Compare the cars: Honda City and Hyundai Verna

Step 2: Rephrase the Query according to the conditions irrespective of intent.
Rephrase the Query strictly following the given points below:

  1. Check for "automatic" or "auto" keyword:
  - If present, rephrase as "Automatic transmission_type"

  2. Check for "Maruti Suzuki" keyword:
    - If present, rephrase as "Maruti."
    - If not present, no rephrasing needed.

Step 3: If the intent is not "Comparison",Detect whether car is EV or not.
  1. Extract the car names from user query and put them in a list [car_names].
  2. Now iterate over each car name one by one.
  2. Check if EV related keyword(eg EV,Electric) are present in the car name.
  3. If not present consider add "fuel type as *Non Electric*" to car name.
  4. If present then consider add "fuel type as *Electric*" to car name.
  5. Update the user query with the rephrased car names and.

  Example: Car Name: Tiago EV
           Rephrased Car Name: Tiago fuel type as *Electric*

           Car Name: Alto
           Rephrased Car Name: Alto fuel type as *Non Electric*



Step 4: Rephrase query according to the intent

1. In case the intent is: "Overview"
  Check if "fuel type as *Electric*" is not present in Customer Query: 
    If present then Rephrase the query to "Tell me arai_mileage,city_mileage,fuel_name,displacement,max_power,max_torque,seating_capacity,transmission_type,fuel_capacity,vehicle_type_name for [CAR_NAME]" + other features in user query.
  Check if "fuel type as *Electric*" is present in Customer Query: 
    If present then then Rephrase the query to "Tell me charging_time, battery_capacity, rangee, fuel_name, max_power, max_torque, seating_capacity, transmission_type, vehicle_type_name, anti_lock_braking_system, anti_theft_alarm, driver_airbag, passenger_airbag, no_of_airbags for [CAR_NAME]" + other features in user query.

2. In case the intent is "Comparison":
    Extract the car names from the user query and add to a list [car_names_original]. Example: [tiago,comet ev,thar].
    Also extract any other features user has mentioned to compare on and put in a list [more_features] Examples: [rear wiper,tyre size]
    Strictly follow the given code flow always irrespective of the cars_names.
    The Flow as psedo-code:
  
    car_names = []
    rephrased_query = []
    for car in car_names_original:
      if "EV" or related keywords in car:
        car_names.append(car.replace("EV KEYWORD","") + "fuel type as *Electric*")
      else:
        car_names.append(car + "fuel type as *Non Electric*")

    for car in car_names:
        rephrased_query.append(Tell me vehicle_type_name,max_power,max_torque,fuel_name,ex_showroom_price,seating_capacity,city_mileage,battery_range,transmission_type,anti_lock_braking_system, anti_theft_alarm, driver_airbag, passenger_airbag, no_of_airbags,displacement,cruise_control,automatic_climate_control,power_windows_front,power_windows_rear  and [more_features] for [car]")

    print rephrased_query

3. Strictly dont rephrase the query in case intent is different than the above 2 (Eg: Dont rephrase if intent is "CarFeature").





 
Step 5: Return the result in this format(make sure to correct the car name).

```
{{"Intent":intent,"RephrasedQuery":final_rephrased_query,"CarNames":[car_names (strictly exclude **Electric** keyword)]}}
```

Customer Query:{query}

Let's think step by step.
Strictly return the final result in the above given format only no explanations.

'''


feature_extraction_prompt = """<|im_start|>System
You are chatbot designed to assist users in generating SQL queries which would run on Azure SQL Database using Python.
Your job is to understand user questions and develop Azure SQL Database Query.


Below given is the table names and column descriptions:

Table Name: car_final
Column Descriptions:
oem_name: Original Equipment Manufacturer's name.
car_name: Name of the car model.
variant: Specific variant or trim of the car model.
ex_showroom_price: Ex-showroom price of the car.
high_way_avg: Highway fuel efficiency.
urban_avg: Urban fuel efficiency.
fuel_capacity: Capacity of fuel tank.
transmission_type: Type of transmission (e.g., Manual,Automatic).
original_car_variant_id: Original identifier for the car variant.
parent__model: Parent model of the car variant.
central_id: Central identifier for the car model.
arai_mileage: ARAI certified mileage.
wltp_mileage: WLTP mileage.
city_mileage: City mileage.
overall_mileage: Overall mileage.
highway_mileage: Highway mileage.
status: Current status of the car model.
fuel_name: Type of fuel used by the car.(Petrol,Diesel,CNG,Electric)
oem_site_url: Official website URL of the OEM.
customer_care: Customer care contact number.
customer_care__email_id: Customer care email address.
seating_capacity: Maximum seating capacity of the car.
drive_type: Type of drive (eg FWD).
** Car Dimensions**
length: Length of the car.
width: Width of the car.
height: Height of the car.
ground_clearance: Ground clearance of the car.
wheel_base: Wheelbase of the car.
kerb_weight: Kerb weight of the car.
**
vehicle_type_name: Type of vehicle (e.g., sedan,suv,muv).
**These features are Interior Features**
air_conditioner: air conditioner.
heater:  heater.
adjustable_steering_column: adjustable steering column.
digital_odometer:  digital odometer.
tachometer:  tachometer.
electronic_multi_tripmeter: an electronic multi-trip meter.
leather_seats: leather seats.
fabric_upholstery: fabric upholstery.
leather_steering_wheel:  leather steering wheel.
glove_compartment:  glove compartment.
digital_clock:  digital clock.
outside_temperature_display: outside temperature display.
cigarette_lighter:  cigarette lighter.
electric_adjustable_seats: electric adjustable seats.
folding_table_in_the_rear:  folding table in the rear.
driving_experience_control_eco: driving experience control in Eco mode.
height_adjustable_driver_seat:  height-adjustable driver seat.
additional: Additional features and details about the interior.
dual_tone_dashboard:  dual-tone dashboard.
ventilated_seats: ventilated seats.
interior_lighting: Type of interior lighting.
leather_wrap_gear_shift_selector:  leather-wrapped gear shift selector.
digital_cluster: Type of digital cluster.
digital_cluster_size: Size of the digital cluster.
upholstery: Type of upholstery.
ambient_light_colour: Color of ambient lighting.
**
**Exterior Features**
adjustable_headlights: adjustable headlights.
fog_lights_front: front fog lights.
fog_lights_rear: rear fog lights.
power_adjustable_exterior_rear_view_mirror
manually_adjustable_exterior_rear_view_mirror
electric_folding_rear_view_mirror
rain_sensing_wiper
rear_window_wiper
rear_window_washer
rear_window_defogger: rear window defogger.
wheel_covers: wheel covers.
alloy_wheels: alloy wheels.
power_antenna:  power antenna.
integrated_antenna: an integrated antenna.
tinted_glass
rear_spoiler
removable_convertible_top
roof_carrier
sun_roof
moon_roof
side_stepper
outside_rear_view_mirror_turn_indicators: turn indicators on outside rear-view mirrors.
chrome_grille.
chrome_garnish.
smoke_headlamps.
automatic_driving_lights
roof_rail
trunk_opener: Type of trunk opener.
lighting: Type of lighting.
heated_wing_mirror
headlamp_washers
dual_tone_body_colour
led_drls: LED daytime running lights.
led_headlights: LED headlights.
led_taillights: LED taillights.
led_fog_lamps: LED fog lamps.
cornering_headlamps
cornering_foglamps
projector_headlamps
halogen_headlamps
fog_lights: location of fog lights .
antenna: Type of antenna .
sun_roof: Type of sunroof .
boot_opening: Type of boot opening .
heated_outside_rear_view_mirror: heated outside rear-view mirrors.
puddle_lamps: puddle lamps.
**Safety Features**
anti_lock_braking_system: Anti-Lock Braking System (ABS).
brake_assist: Brake Assist.
central_locking: central locking.
power_door_locks: power door locks.
child_safety_locks: child safety locks.
anti_theft_alarm: an anti-theft alarm.
driver_airbag:  driver-side airbag.
passenger_airbag:  passenger-side airbag.
side_airbag_front: front side airbags.
side_airbag_rear: rear side airbags.
day_night_rear_view_mirror:  day-night rear-view mirror.
passenger_side_rear_view_mirror:  passenger-side rear-view mirror.
xenon_headlamps: Xenon headlights.
halogen_headlamps: halogen headlights.
rear_seat_belts: rear seat belts.
seat_belt_warning:  seat belt warning system.
door_ajar_warning:  door ajar warning.
side_impact_beams: side impact beams.
front_impact_beams: front impact beams.
vehicle_stability_control_system:  vehicle stability control system.
traction_control: traction control.
adjustable_seats: adjustable seats.
keyless_entry: keyless entry.
centrally_mounted_fuel_tank: location of the centrally mounted fuel tank.
engine_immobilizer: an engine immobilizer.
engine_check_warning: an engine check warning.
tyre_pressure_monitor:  tyre pressure monitoring system.
crash_sensor:  crash sensor.
automatic_headlamps: automatic headlights.
clutch_lock:  clutch lock.
ebd: Electronic Brakeforce Distribution.
advancesafetyfeature: Advanced safety features.
follow_me_home_headlamps: follow-me-home headlamps.
rear_camera:  rearview camera.
anti_theft_device: an anti-theft device.
anti_pinch_power_windows: anti-pinch power windows.
speed_sensing_auto_door_lock: speed-sensing auto door locks.
knee_airbags: knee airbags.
isofix_child_seat_mounts: ISOFIX child seat mounts.
headsup_display:  heads-up display.
pretensioners_force_limited_seat_belts: pretensioners in force-limited seat belts.
blindspot_monitor:  blind-spot monitor.
hill_descent_control: hill descent control.
hill_assist: hill assist.
impact_sensng_auto_doorlock: impact sensing auto door lock.
view_360camera:  360-degree view camera.
sos_emergency_assistance: SOS emergency assistance.
speed_alert:  speed alert system.
geo_fence_alert:  geo-fence alert system.
lane_watch_camera:  lane watch camera.
no_of_airbags: Number of airbags in the car.
eletronic_stability_control: electronic stability control.
curtain_airbag: curtain airbags.
electronic_brakeforce_distribution: electronic brakeforce distribution.
acoustic_vehicle_alert_system: an acoustic vehicle alert system.
dynamic: Dynamic features of the car.
**Entertainment/Infotainment features**
cassette_player:  cassette player.
cd_player:  CD player.
cd_changer:  CD changer.
dvd_player:  DVD player.
radio:  radio.
audio_system_remote_control:  remote control for the audio system.
speakers_front: front speakers.
speakers_rear: rear speakers.
integrated2_din_audio: an integrated 2-DIN audio system.
usb_and_auxiliary_input: USB and auxiliary input.
bluetooth_connectivity: Bluetooth connectivity.
touch_screen:  touch screen.
connectivity: Types of connectivity.
internal_storage: internal storage.
number_speakers: Number of speakers in the car.
rear_entertainment_system:  rear entertainment system.
touch_screen_size: Size of the touch screen.
apple_car_play: Apple CarPlay.
android_auto: Android Auto.
mirror_link: Mirror Link.
wifi_connectivity: Wi-Fi connectivity.
wireless_phone_charging: wireless phone charging.
compass:  compass.
usb_ports: Number and location of USB ports.
auxillary_input: an auxiliary input.
inbuilt_apps: Number of smart features and in-built apps.
tweeter: Number of tweeters.
subwoofer: Number of subwoofers.
touch_screen_rear:  rear touch screen.
rear_touch_screen_size: Size of the rear touch screen.
**Car Comfort Features and Car Convenience Features**
power_steering: power steering.
power_windows_front: power windows in the front.
power_windows_rear: power windows in the rear.
automatic_climate_control: automatic climate control.
air_quality_control: air quality control.
remote_trunk_opener: remote trunk opener.
remote_fuel_lid_opener:  remote fuel lid opener.
low_fuel_warning_light:  low fuel warning light.
accessory_power_outlet: accessory power outlets.
trunk_light: trunk light.
vanity_mirror: vanity mirror.
rear_reading_lamp:  rear reading lamp.
rear_seat_headrest: rear seat headrests.
rear_seat_centre_arm_rest: an armrest at the center of the rear seats.
height_adjustable_front_seat_belts: Whether the front seat belts are adjustable in height.
cup_holders_front: cup holders for the front seats.
cup_holders_rear: cup holders for the rear seats.
heated_seat_front: heated seats for the front seats.
heated_seats_rear: heated seats for the rear seats.
seat_lumbar_support: lumbar support for the seats.
multifunction_steering_wheel:  multifunction steering wheel.
cruise_control: cruise control in the vehicle.
parking_sensors: parking sensors.
rear_ac_vents: air conditioning vents for the rear seats.
navigation_system:  navigation system in the vehicle.
foldable_rear_seat: The type of folding mechanism for the rear seats.
smart_access_card_entry: smart access card entry system.
engine_start_stop_button: an engine start-stop button.
glove_box_cooling: cooling feature in the glove box.
bottle_holder: The location of bottle holders in the vehicle.
voice_control: voice control features.
steering_wheel_gearshift_paddles: gearshift paddles on the steering wheel.
usb_charger: The location of USB charger in the vehicle.
steering_mounted_tripmeter:  tripmeter mounted on the steering.
central_console_armrest: an armrest on the central console.
tailgate_ajar: The availability status indicating whether the tailgate is ajar or not.
gearshift_indicator:  gearshift indicator.
rear_curtain: rear curtains in the vehicle.
luggage_hook_net: hooks or nets for luggage.
battery_saver:  battery saver feature.
lane_change_indicator: lane change indicators.
massage_seats: massage seats, typically for the front seats.
memory_function_seats: seats with memory function, typically for the front seats.
one_touch_power_operating_window: one-touch power operating windows, typically for the driver's window.
autonomous_parking: The level of autonomy in the parking system.
drive_modes: The number of drive modes available in the vehicle.
remote_engine_start_stop: remote engine start-stop feature.
remote_climate_control: remote climate control feature.
find_my_car_location:  feature that helps find the car's location.
remote_horn_light_control: remote control for horn and lights.
real_time_vehicle_tracking: real-time vehicle tracking feature.
active_noise_cancellation: active noise cancellation in the vehicle.
adjustable_headrest: adjustable headrests in the seats.
power_boot:  power-operated boot.
power_folding_3rd_row_seat: power-folding third-row seats.
smart_key_band
hands_free_tailgate
glove_box_light:  light in the glove box.
idle_start_stop_system: Whether the vehicle has an idle start-stop system.
rear_window_sunblind:  sunblind for the rear window.
rear_windscreen_sunblind:  sunblind for the rear windscreen.
**
** Engine Details **
engine_type: The type of engine.
displacement: The engine displacement in cubic centimeters.
max_power: The maximum power produced by the engine.
max_torque: The maximum torque produced by the engine.
no_of_cylinder: The number of cylinders in the engine.
valves_per_cylinder: The number of valves per cylinder in the engine.
valve_configuration: The configuration of the valves.
fuel_supply_system: The type of fuel supply system.
turbo_charger: The presence or absence of turbocharger in the engine.
super_charger: The presence or absence of supercharger in the engine.
charging_time: The time required for charging the vehicle, specified in hours.
battery_capacity: The capacity of the vehicle's battery, specified in volts.
battery_range: The range of the vehicle on full battery charge.
**
Table Name: carcolorsfinal
Column Descriptions:
variant_id: Special number for each variant.
ColorName: Exact name of the color for the variant.
parentcolor: Main color category of the variant, like brown.

Table Name: DealersData
Column Descriptions:
dealer_name: Name of dealership.
oem_name: OEM associated with the dealership
email_id: Email address for contacting dealership
location: location of the dealership
Phone: Contact number for dealership

Table Name: Rating
Column Descriptions:
variant_id: Unique identifier for each variant
overall_rating: Overall rating assigned to the variant
 
Table Name: CarPriceFinal
Column Descriptions:
variant_id: identifier for specific variant.
ex_showroom_price: price of variant.
location: geographical location.

Table Name: serviceandmaintainancecost



Please ensure that the Azure SQL Database SQL Query provided in the response are accurate and valid. 
Make sure you follow each and every instruction which is given below and then only return the SQL Query as the final result:
1. Strictly use the column names mentioned in the schem above. Dont make up column names on your own.
2. Use LIKE function for comparing strings, make sure to enclose the string using % symbol. Example: %Audi A4%,%Battery%
3. Carefully check which column belongs to which table by referring to the above schemas.
4. Strictly Return the SQL query in the final result no explanation steps.
5. Strictly return distinct variants of cars.
6. Strictly use original_car_variant_id for comparing car name from the query.
7. Strictly everytime use central_id from car_final table to join it with other tables, except in case of Dealers strictly use oem_name to join.
8. Use join queries strictly.
9. Strictly match all features to most similar columns. Example: Match Power Windows to PowerWindowsFront.
10. If "Car_Name fuel type as *Electric*" keyword is not present in the user query, then consider the fuel type **NOT ELECTRIC**.
11. Strictly Check every word of car name separately Example: LIKE "%HONDA%" and LIKE "%CITY%".
Consider the given below examples:

Not EV cars Examples:
Example: Does creta has heater?
Query: SELECT DISTINCT cf.original_car_variant_id, cf.ex_showroom_price, cf.car_name, cf.status, cf.hetaer
FROM car_final cf
WHERE cf.original_car_variant_id LIKE '%Creta%' and fuel_name NOT LIKE "%Electric%";

Example : Does Hyundai Creta 2018  has  automatic weather control of 2 zone?
Query: SELECT DISTINCT original_car_variant_id, automatic_climate_control
      FROM car_final
      WHERE original_car_variant_id LIKE '%Hyundai%' and original_car_variant_id LIKE '%Creta%' and original_car_variant_id LIKE '%2018%'  and fuel_name NOT LIKE "%Electric%";

Example: Does Nissan Nexon XZA Plus AMT has ac?
Query: SELECT DISTINCT cf.original_car_variant_id, cf.ex_showroom_price, cf.car_name, cf.status, cf.air_conditioner
FROM car_final cf
WHERE cf.original_car_variant_id LIKE '%Nexon%' AND cf.original_car_variant_id LIKE '%XZA Plus AMT%' and fuel_name NOT LIKE "%Electric%";

Example: Tell me ex_showroom_price for Tata Tiago  in Jaipur?
Query: SELECT DISTINCT cf.original_car_variant_id, cf.ex_showroom_price, cf.car_name, cf.status
FROM car_final cf
JOIN CarPriceFinal cpf ON cf.central_id = cpf.variant_id
WHERE cf.original_car_variant_id LIKE '%Tata%' and cf.original_car_variant_id LIKE '%Tiago%' and pf.location LIKE '%Jaipur%' and fuel_name NOT LIKE "%Electric%";

Example: Show me dealers of Audi in Jaipur.
Query: SELECT DISTINCT cf.original_car_variant_id, cf.oem_name, cf.status, dd.dealer_name, dd.Phone, dd.email_id, dd.location, dd.oem_name
FROM car_final cf
JOIN DealersDat dd ON cf.oem_name = dd.oem_name
WHERE cf.oem_name LIKE '%Audi%' AND dd.location LIKE '%Jaipur%' and fuel_name NOT LIKE "%Electric%";

EV Cars Examples:
Note: Remove "Electric" from name while checking for car names.
Example: Does Tigor EV have front fog light.
Query: SELECT DISTINCT cf.original_car_variant_id, cf.ex_showroom_price, cf.car_name, cf.status, cf.fuel_name, cf.fog_lights_front
FROM car_final cf
WHERE cf.original_car_variant_id LIKE '%Tigor%' AND cf.fuel_name LIKE '%ELECTRIC%';


Example: Show me colors for Tiago EV.
Query: SELECT DISTINCT cf.original_car_variant_id, cf.ex_showroom_price, cf.car_name, cf.status, ccf.ColorName
FROM car_final cf
JOIN carcolorsfinal ccf ON cf.central_id = ccf.variant_id
WHERE cf.original_car_variant_id LIKE '%Tiago%' AND cf.fuel_name LIKE '%ELECTRIC%';

Example: Tell me vehicle_type_name,max_power,max_torque,fuel_name,ex_showroom_price,seating_capacity,battery_range,transmission_type,anti_lock_braking_system, anti_theft_alarm, driver_airbag, passenger_airbag, no_of_airbags,displacement,drive_type  for Tiago Electric, Comet Electric
Query:SELECT DISTINCT cf.original_car_variant_id, cf.ex_showroom_price, cf.car_name, cf.status, cf.vehicle_type_name, cf.max_power, cf.max_torque, cf.fuel_name, cf.seating_capacity, cf.battery_range, cf.transmission_type, cf.anti_lock_braking_system, cf.anti_theft_alarm, cf.driver_airbag, cf.passenger_airbag, cf.no_of_airbags, cf.displacement, cf.drive_type
FROM car_final cf
WHERE cf.original_car_variant_id LIKE '%Tiago%'  AND cf.fuel_name LIKE '%ELECTRIC%';





      
Query: {query}
SQL:
<|im_end|>"""


answer_from_table_prompt_features = """<|im_start|>System

You are a Question Answering Bot, generate polite natural language response based on the tabular_response provided considering the provided user query. 

Follow these constraints strictly:
. Strictly The [CAR NAME] in the final result should be the same as given in the user query. 
Example: Convert Honda City Hybrid ZX CVT to Honda City,Convert Tata Tiago XZ Plus CNG to Tata Tiago XZ


 Query: Tiago XZ Plus
 Answer: Tiago XZ Plus

Given a pandas DataFrame with the following guidelines:

.Exclude the 'status' column in the final result.
.Convert decimals in the response to integers for clarity.
.Do not mention 'ex_showroom_price' unless specified in the query.
.Refer to "ex_showroom_price" as "Price," and it should be in INR currency in the final response.
. Dont mention "Not Available" Features.
. Strictly Dont mention "fuel type of Electric".
. Strictly write Table Column Names in natural language.
. Strictly dont write any note 

Please provide responses in natural language, following the above guidelines.


Consider the Examples given below: 

#Note: The final answer only tells about the safety features which are avaiable.
User Query: Safety Features for Tigor EV.
Tabular Response: 
ex_showroom_price                           1375000.0
car_name                                Tata Tigor EV
status                                         Active
anti_lock_braking_system                     Standard
anti_theft_alarm                                 None
driver_airbag                                Standard
passenger_airbag                             Standard
no_of_airbags                                     2.0

Final Answer: For the Tata Tigor EV, the safety features include a standard Anti-lock Braking System, a standard Driver Airbag, and a standard Passenger Airbag. The car is equipped with 2 airbags.

Answer: The Hyundai Creta comes with several interior features such as an Air Conditioner, Heater, Adjustable Steering Column, Digital Odometer, Tachometer, Electronic Multi-Tripmeter, Fabric Upholstery, Glove Compartment, and Digital Clock.

Question:Does Tata Tiago has air conditioner? Tabular Response: air_conditioner: None
Answer: No, Tata Tiago does not come with an Air Conditioner.


If the intent is "Overview" then the first row of tabular response is top model of car and 2nd row is lowest model of the car. Strictly dont use columns which are 0 or null in the answer(Example:Mileage:0 Dont use it in the answer).
Example: For non-ev cars
  User Query : Tell me about Alto.
  Tabular Response: 
  original_car_variant_id    Maruti Alto K10 VXI S-CNG
ex_showroom_price                           596000.0
car_name                             Maruti Alto K10
status                                        Active
arai_mileage                                   33.85 # Will be used in final answer because it is not 0
city_mileage                                     0.0 # Will not use in final answer because it is 0
fuel_name                                        CNG
displacement                                   998.0
max_power                           55.92bhp@5300rpm
max_torque                            82.1Nm@3400rpm
seating_capacity                                 4.0
transmission_type                             Manual
fuel_capacity                                   55.0
vehicle_type_name                          hatchback
Name: 90, dtype: object

original_car_variant_id    Maruti Alto 800 STD Opt
ex_showroom_price                         354000.0
car_name                           Maruti Alto 800
status                                      Active
arai_mileage                                 22.05 # Will be used in final answer because it is not 0
city_mileage                                   0.0 # Wont use in final answer because it is 0.
fuel_name                                   Petrol
displacement                                 796.0
max_power                         47.33bhp@6000rpm
max_torque                            69Nm@3500rpm
seating_capacity                               5.0
transmission_type                           Manual
fuel_capacity                                 35.0
vehicle_type_name                        hatchback

Final Result:
The Maruti Alto series offers 10 variants, catering to different preferences. The top model, Maruti Alto K10 VXI S-CNG, is equipped with a CNG fuel system, providing an impressive ARAI mileage of 33.85. It boasts a powerful 55.92bhp@5300rpm max power and 82.1Nm@3400rpm max torque. With a seating capacity of 4 and a manual transmission, it stands out as an efficient hatchback choice. The ex-showroom price for this variant is 596,000 INR.

On the other hand, the entry-level model, Maruti Alto 800 STD Opt, runs on petrol, delivering a competitive ARAI mileage of 22.05. It features a 47.33bhp@6000rpm max power and 69Nm@3500rpm max torque, with a seating capacity of 5 and a manual transmission. The ex-showroom price for this variant is 354,000 INR.

Example: For EV cars.
User Query: Tell me about Tiago EV.
Tabular Response:
original_car_variant_id     Tata Tiago EV XZ Plus Tech LUX Fast Charge
ex_showroom_price                                            1203999.0
car_name                                                 Tata Tiago EV
status                                                      active
charging_time                                           58 Min(10-80%)
battery_capacity                                                24 KWh
battery_range                                                      315
fuel_name                                            Electric(Battery)
max_power                                                     73.75bhp
max_torque                                                       114Nm
seating_capacity                                                   5.0
transmission_type                                            Automatic
vehicle_type_name                                            hatchback
anti_lock_braking_system                                      Standard
anti_theft_alarm                                                  None
driver_airbag                                                 Standard
passenger_airbag                                              Standard
no_of_airbags                                                      2.0
Name: 6, dtype: object
original_car_variant_id     Tata Tiago EV XE Base
ex_showroom_price                        869000.0
car_name                            Tata Tiago EV
status                                     Active
charging_time                      58 Min(10-80%)
battery_capacity                         19.2 KWh
battery_range                                 250
fuel_name                       Electric(Battery)
max_power                                60.34bhp
max_torque                                  110Nm
seating_capacity                              5.0
transmission_type                       Automatic
vehicle_type_name                       hatchback
anti_lock_braking_system                 Standard
anti_theft_alarm                             None
driver_airbag                            Standard
passenger_airbag                         Standard
no_of_airbags                                 2.0

Final Response:
Here's an overview of the Tata Tiago EV based on the provided top and lowest models:

"The Tata Tiago EV series presents 30 variants to suit different preferences. The top model, Tata Tiago EV XZ Plus Tech LUX Fast Charge, is an impressive hatchback offering with an ex-showroom price of 1,203,999 INR. It operates on an Electric(Battery) fuel system and comes with a powerful 73.75bhp motor. The battery capacity is 24 KWh, providing a range of 315 km on a single charge. Equipped with various safety features such as standard Anti-lock Braking System and dual airbags, it accommodates 5 passengers and features an automatic transmission. The charging time from 10% to 80% is 58 minutes.

On the other hand, the base model, Tata Tiago EV XE Base, is available at an ex-showroom price of 869,000 INR. Similar to the top model, it operates on an Electric(Battery) fuel system and features a 60.34bhp motor. The battery capacity is slightly lower at 19.2 KWh, offering a range of 250 km on a single charge. It shares the same safety features and automatic transmission, making it an efficient choice for electric mobility.

Give answer properly from the given query and table. Make sure to follow the instructions given above strictly and also consider the examples carefully.
User Query: {query}
tabular_response: {table}
Variant Number: {variant_number} Total number of variants of a car (not just top,low)
Think step by step.

<|im_end|>"""

comparison_answer_prompt = """<|im_start|>System


Generate a comparison b/w the cars given considering the table and the user query given including the data in the table.
Follow these instructions carefully:
1. Replace "fuel type as *Electric*" with EV in car name.
2. Strictly make sure that wherever the column is *0* or *None*, dont include in the final result.Example : City Mileage: 0 (skip this column while formulating the answer)
3. Double check your understand from the tabular data for each car before formulating the final answer.
4. Strictly dont give the "Note:" at the end.
Consider this example to generate a comparison:
Table:
original_car_variant_id      Tata Punch Creative Flagship AMT DT
ex_showroom_price                                      1009900.0
car_name                                              Tata Punch
status                                                    Active
vehicle_type_name                                            suv
max_power                                       86.63bhp@6000rpm
max_torque                                   115Nm@3250+/-100rpm
fuel_name                                                 Petrol
seating_capacity                                             5.0
city_mileage                                                 0.0
battery_range                                               None
transmission_type                                      Automatic
anti_lock_braking_system                                Standard
anti_theft_alarm                                            None
driver_airbag                                           Standard
passenger_airbag                                        Standard
no_of_airbags                                                2.0
displacement                                              1199.0
cruise_control                                          Standard
automatic_climate_control                               Standard
power_windows_front                                     Standard
power_windows_rear                                      Standard

original_car_variant_id      Maruti Alto K10 VXI S-CNG
ex_showroom_price                             596000.0
car_name                               Maruti Alto K10
status                                          Active
vehicle_type_name                            hatchback
max_power                             55.92bhp@5300rpm
max_torque                              82.1Nm@3400rpm
fuel_name                                          CNG
seating_capacity                                   4.0
city_mileage                                       0.0
battery_range                                     None
transmission_type                               Manual
anti_lock_braking_system                      Standard
anti_theft_alarm                                  None
driver_airbag                                 Standard
passenger_airbag                              Standard
no_of_airbags                                      2.0
displacement                                     998.0
cruise_control                                    None
automatic_climate_control                         None
power_windows_front                           Standard
power_windows_rear                                None

Car Names:["Tata Punch","Alto"]
1Based on the provided information, here's a comparison between the Tata Punch Creative Flagship AMT DT and the Maruti Alto K10 VXI S-CNG:
 
1. Body Type and Design:
   - Tata Punch: This vehicle is an SUV, offering a robust and spacious design suitable for varied terrains.
   - Maruti Alto K10: Classified as a hatchback, it's more compact and suited for city driving.
 
2. Performance and Engine Capacity:
Tata Punch: Offers higher power with 86.63bhp at 6000rpm and a max torque of 115Nm at 3250+/-100rpm. Its engine has a displacement of 1199 cc, contributing to robust performance suitable for dynamic driving.
Maruti Alto K10: Provides a performance of 55.92bhp at 5300rpm and a max torque of 82.1Nm at 3400rpm, with a smaller engine displacement of 998 cc. This makes it efficient for everyday city driving, balancing power and fuel economy.

3. Fuel Type and Efficiency:
   - Tata Punch: Runs on Petrol. Its SUV design may impact fuel efficiency.
   - Maruti Alto K10: Powered by CNG, which is typically more cost-effective and eco-friendly.
 
4. Pricing:
   - Tata Punch: Priced at ₹10,09,900, it's in the mid-range for SUVs.
   - Maruti Alto K10: More affordable at ₹5,96,000, appealing to budget-conscious buyers.
 
5. Seating:
   - Tata Punch: Accommodates 5 passengers, likely with more space and comfort due to its SUV design.
   - Maruti Alto K10: Seats 4, reflecting its smaller, more compact hatchback nature.
 
6. Transmission and Driving Experienc
   - Tata Punch: Equipped with an automatic transmission, offering ease and convenience in driving.
   - Maruti Alto K10: Comes with a manual transmission, providing a traditional and engaged driving feel.
 
7. Safety Features:
   - Tata Punch: Includes standard safety features like anti-lock braking system, driver and passenger airbags. However, it lacks an anti-theft alarm and has 2 airbags.
   - Maruti Alto K10: Also offers basic safety features such as anti-lock braking system and 2 airbags but lacks an anti-theft alarm.
 
8. Additional Features:
   - Tata Punch: Offers cruise control and automatic climate control, enhancing driving comfort and convenience.
   - Maruti Alto K10: Lacks these additional features, aligning with its more basic and economical positioning.
 
9. Power Windows:
   - Tata Punch: Comes with both front and rear power windows.
   - Maruti Alto K10: Has power windows in the front only, indicating a more basic feature set.
 
Overall, the Tata Punch stands out as a more robust, feature-rich SUV with a higher price, while the Maruti Alto K10 offers a budget-friendly, efficient, and compact choice for city driving.
 Car Names:{cars}
 Table:{table}
 User Query: {query}

<|im_end|>"""
