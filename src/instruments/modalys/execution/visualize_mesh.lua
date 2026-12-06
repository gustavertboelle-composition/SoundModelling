local str = require("string")

local folder = os.getenv("FOLDER_NAME")

local folder_path = "outputs/" .. folder
local file = str.sub(folder, 5) .. "_mesh.mesh"
local filepath = "outputs/" .. folder .. "/" .. file

print(filepath)

local mesh = modalys.make_mesh{
    kind = "read-from-file",
    path = filepath
}

modalys.view_mesh(mesh)