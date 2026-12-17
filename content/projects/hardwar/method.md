---
title: "Hardwar+ · How it is made"
linkTitle: "How it is made"
description: How the simulation, the renderer and the original game data work together, from the hangar door to the flight deck.
aliases: [/hardwar/method/]
weight: 10
---

## Inside the airlock

At Alpha Trading Post, launch a Silver Y and watch the lamps along the pressure door. As the lock seals, the camera looks back across the Moth. The lights advance through six stages, then the view moves into the cockpit.

The new lights follow the door’s position in the simulation. The original sign still tells pilots when the airlock is **Clear** or **In use**. Rebuilding the room this way keeps the original launch timing and docking rules.

[Compare the hangar and watch the launch](/projects/hardwar/#bay)

## The simulation and the renderer

The 64-bit C core runs the economy, other pilots, missions and flight. Hardwar+ advances the simulation 60 times a second, up from 27. Steering is scaled for the shorter steps so increasing the update rate keeps the game clock running at the same speed.

We used Godot for the first version of the display. The current preview uses our own renderer with SDL 3 and a choice of Direct3D 12 or Vulkan. It draws the world, instruments and terminal screens from the simulation’s changing data.

## Checking the changes

We use Hardwar UIM.06 as the reference. For hangars, we check door movement and clearance across all six layouts. For new buildings, we check that pilots can still reach their docking bays. Replaying a flight helps us spot when a change to the scenery affects a route.

Some differences are intentional. The player’s Moth banks more readily at low speed. In **Fixed** mode, a trader turned away by a full seller looks elsewhere instead of immediately trying the same seller again. **Original 1998** turns off optional fixes independently of the graphics.

## Your copy of the game

Hardwar+ reads the original pictures, sounds, music, video and text from your installation. It keeps its settings, terrain cache and saved games in a separate user folder.

[Check requirements and editions](/projects/hardwar/#requirements)
