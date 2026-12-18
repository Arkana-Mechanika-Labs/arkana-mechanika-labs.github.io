---
title: KRATER VI · How it is made
linkTitle: How it is made
description: How KRATER VI connects the original simulation to a new cockpit, rebuilt hangars and a native Windows renderer.
url: /projects/krater-vi/method/
aliases: [/projects/hardwar/method/, /hardwar/method/]
weight: 10
---

## On final approach

As the Silver Y approaches a hangar, the guide reads the position of the door and the line of approach. The station decides when the lock is free. The display turns that information into a distance, a steering cue and a hold signal.

Inside the airlock, the lights follow the door’s movement. The number on the wall identifies the lock. The number beside **EQUALISING** identifies the landing pad. As the landing gear settles, the pad lights change from amber to blue.

[See the approach and landing](/projects/krater-vi/#ship)

## Building Alpha

We rebuilt 21 sites in Alpha, from the trading post to the Lazarus factories. At Lazarus Moths, two welding arms and four inspection arms move over the airframes. Each arm follows its own cycle. The flashes illuminate the metal beneath the tools.

The new buildings follow the original layout. Keeping airlocks at their original coordinates lets pilots approach the same entrances. We check the routes around new structures and the clearance of the moving doors across all six hangar layouts.

[Watch the assembly line](/projects/krater-vi/#titan)

## The simulation and the renderer

The 64-bit C core runs the economy, other pilots, missions and flight. KRATER VI advances the simulation 60 times a second, up from 27. Steering is scaled for the shorter steps so the game clock runs at the same speed.

Our renderer uses SDL 3 with Direct3D 12 or Vulkan. It draws the world, instruments and terminal screens from the simulation’s changing data. The lighting, cockpit and computer displays can change without altering your gameplay rules.

## Checking the changes

We use *Hardwar* UIM.06 as the reference. When we change how the engine sets up a new world, we replay the seven solo careers and compare the results with the previous build. Other tests follow mission events, pilot orders and equipment purchases.

A trade-in is a good example. Each of the six bays can be empty, hold a Moth for sale or contain a Moth belonging to the buyer or another pilot. We test all 4,096 combinations to check that the dealer takes the buyer’s first matching Moth, even when a more valuable one is parked farther down the row.

Some gameplay changes are intentional. In **Fixed** mode, a trader who finds a seller’s bays full waits 30 game minutes before trying that seller again. **Original 1998** switches off optional fixes independently of the graphics.

## Your copy of the game

KRATER VI reads the original pictures, sounds, music, video and text from your installation. It keeps its settings, terrain cache and saved games in a separate user folder.

[Check requirements and editions](/projects/krater-vi/#requirements)
