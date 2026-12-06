package.path = package.path .. ";C:/Users/gusta/Documents/VSCode/Resynthesis/src/instruments/modalys/geometry/?.lua"

local geometry = require("geometry")
require("tools")

local sphere = geometry.create_sphere(1)

modalys.view_mesh(sphere)