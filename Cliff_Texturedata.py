import unreal

ASSET = "/PythonCliffTool/NewDataAsset.NewDataAsset"
SLOT = 0

def patch(obj, asset):
    for prop in ("texture_data", "TextureData"):
        try:
            data = obj.get_editor_property(prop)
        except:
            continue

        for inner in ("texture_data", "TextureData"):
            try:
                arr = data.get_editor_property(inner)
                if len(arr) <= SLOT:
                    continue
                arr[SLOT] = asset
                try:
                    data.set_editor_property(inner, arr)
                except:
                    pass
                obj.set_editor_property(prop, data)
                obj.modify()
                return True
            except:
                pass

        try:
            if len(data) > SLOT:
                data[SLOT] = asset
                obj.set_editor_property(prop, data)
                obj.modify()
                return True
        except:
            pass

    return False

def main():
    asset = unreal.load_asset(ASSET)
    if not asset:
        unreal.log_error(f"Could not load: {ASSET}")
        return

    actors = unreal.get_editor_subsystem(
        unreal.EditorActorSubsystem
    ).get_selected_level_actors()

    if not actors:
        unreal.log_warning("No actors selected.")
        return

    ok = 0

    with unreal.ScopedEditorTransaction("Patch Cliff TextureData"):
        for actor in actors:
            success = patch(actor, asset)

            if not success:
                try:
                    for comp in actor.get_components_by_class(unreal.ActorComponent):
                        if patch(comp, asset):
                            success = True
                            break
                except:
                    pass

            if success:
                ok += 1
            else:
                unreal.log_warning(f"Failed: {actor.get_name()}")

    unreal.log(f"TextureData patch complete: {ok}/{len(actors)} patched.")

main()
