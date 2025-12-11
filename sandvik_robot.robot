*** Settings ***
Library    sandvik_utils.py

*** Test Cases ***
Drill Efficiency Data Driven
    [Template]    Verify Drill Efficiency
    120    15    8.0
    200    25    8.0
    90     10    9.0

Tool Wear Data Driven
    [Template]    Verify Tool Wear
    200    0.3    250    200
    150    0.2    180    100
    300    0.4    300    300

Crusher Output Data Driven
    [Template]    Verify Crusher Output
    150    5    30
    200    4    50
    100    2    50

*** Keywords ***
Verify Drill Efficiency
    [Arguments]    ${penetration_rate}    ${energy_input}    ${expected}
    ${efficiency}=    Calculate Drill Efficiency    ${penetration_rate}    ${energy_input}
    Should Be Equal As Numbers    ${efficiency}    ${expected}

Verify Tool Wear
    [Arguments]    ${cutting_speed}    ${feed_rate}    ${material_hardness}    ${threshold}
    ${wear}=    Predict Tool Wear    ${cutting_speed}    ${feed_rate}    ${material_hardness}
    Log    Tool wear index is ${wear}
    Should Be True    ${wear} >= ${threshold}

Verify Crusher Output
    [Arguments]    ${feed_size}    ${reduction_ratio}    ${expected}
    ${output}=    Simulate Crusher Output    ${feed_size}    ${reduction_ratio}
    Should Be Equal As Numbers    ${output}    ${expected}


