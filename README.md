# Dataset -- Characterization of Unbalance in Rotating Systems

## Overview

This repository contains the experimental dataset used for the characterization of unbalance in rotating systems under different operating conditions and domain discrepancy scenarios.

The data were acquired on an experimental test bench composed of a main shaft driven by an electric motor, a triaxial accelerometer, and an incremental encoder, operating at different rotational speeds and unbalance configurations, including tests with interference from a second rotating shaft.

The dataset was structured for applications in vibration analysis, machine learning, domain adaptation, and intelligent fault diagnosis.

------------------------------------------------------------------------

## Acquisition Parameters

-   Sampling frequency: **1 kHz**
-   File format: **CSV**
-   Separator: **comma (, )**
-   Simultaneous acquisition on the three axes of the triaxial accelerometer
-   Incremental encoder: **1 pulse per revolution (1 PPR)**
-   Acquisition duration: defined to ensure **steady-state operation** in each test
-   Accelerometer configuration: measurement range set to ±2 g

------------------------------------------------------------------------

## File Naming Convention

All files follow the pattern:

    test_<unbalance_configuration>_<speed>.csv

Where:

-   `<unbalance_configuration>`: identifies the type and level of unbalance applied to the system (main shaft and, when applicable, the condition of the second shaft).
-   `<speed>`: main shaft rotational speed in RPM.

| File Name | Detail |
|--------|-------------|
| test_X_Y  | X – 1 to 5, corresponding to the unbalance configurations of shaft 1 <br> Y – 500, 1000, or 2000, test rotational speeds |
| test_AB_Y | A – 1 or 2, where 1: shaft 2 balanced, 2: shaft 2 unbalanced <br> B – 1 to 5, corresponding to the unbalance configurations of shaft 1 <br> Y – 500, 1000, or 2000, test rotational speeds |

This standardization ensures experimental traceability and allows each file to be directly associated with the physical test conditions.

------------------------------------------------------------------------

## File Structure

Each CSV file contains synchronized time-domain measurements of vibration and rotation with the following header:

    X, Y, Z, RPM, sec, usec

### Column Description


| Column | Unit        | Description                                        | Data Type    |
|--------|-------------|----------------------------------------------------|--------------|
| X      | g (ou m/s²) | Vibration signal on the X-axis of the accelerometer|Float         |
| Y      | g (ou m/s²) | Vibration signal on the Y-axis of the accelerometer|Float         |
| Z      | g (ou m/s²) | Vibration signal on the Z-axis of the accelerometer|Float         |
| RPM    | rpm         | Instantaneous rotational speed estimated from the encoder|Float         |
| sec    | s           | Integer part of the time since the start of acquisition |Integer       |
| usec   | µs          | Fractional part of the time in microseconds        |Integer       |

The `sec` and `usec` columns compose the acquisition timestamp, enabling precise reconstruction of the time base and synchronization between vibration and rotational speed.

------------------------------------------------------------------------

## Experimental Conditions

The tests were conducted at the following main shaft speeds:

-   500 RPM (low speed)
-   1000 RPM (medium speed)
-   2000 RPM (high speed)

Different levels of unbalance were applied through the controlled insertion of masses on the main shaft flange. Additional tests included the operation of a second rotating shaft, introducing controlled dynamic interference and characterizing domain discrepancy scenarios.

The unbalance masses applied to the main shaft were defined incrementally to evaluate the system’s vibrational response under different levels of centrifugal excitation. The following masses were used: 0 g (balanced condition), 2.1 g, 5 g, 7.9 g, and 10.8 g, fixed at a constant radial position on the shaft flange. This ensured that the experimental variation was exclusively associated with the magnitude of the eccentric mass.

This approach made it possible to analyze the approximately proportional relationship between centrifugal force (F ∝ m·ω²) and the measured vibration amplitude, as well as to provide different severity levels for training and validation of machine learning models.

In specific tests, masses were also applied to the second shaft in order to introduce controlled dynamic interference and simulate domain discrepancy between experimental scenarios.

------------------------------------------------------------------------

## Notes

-   All data were collected in a controlled laboratory environment.
-   The signals underwent prior visual validation to ensure integrity and consistency.
-   The dataset represents realistic scenarios with harmonic overlap and interference between multiple rotating shafts.
