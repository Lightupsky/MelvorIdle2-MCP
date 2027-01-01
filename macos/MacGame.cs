// Godot 4.8 game project entry adapted from GodotPluginsInitializerGenerator.
// Copyright (c) Godot Engine contributors. MIT license, see Godot-LICENSE.txt.
using System;
using System.Reflection;
using System.Runtime.InteropServices;
using Godot.Bridge;
using Godot.NativeInterop;

namespace GodotPlugins.Game;
internal static class Main
{
    [UnmanagedCallersOnly(EntryPoint = "godotsharp_game_main_init")]
    private static godot_bool InitializeFromGameProject(IntPtr godot, IntPtr managed, IntPtr native, int size)
    {
        try
        {
            NativeFuncs.Initialize(native, size);
            Marshaling.Initialize();
            var resolver = new GodotDllImportResolver(godot);
            NativeLibrary.SetDllImportResolver(typeof(Godot.GodotObject).Assembly, resolver.OnResolveDllImport);
            ManagedCallbacks.Create(managed);
            var game = Assembly.Load("GamesByMalcs.Melvor2");
            ScriptManagerBridge.LookupScriptsInAssembly(game);
            StartupHook.Initialize();
            return godot_bool.True;
        }
        catch (Exception error)
        {
            Console.Error.WriteLine(error);
            return godot_bool.False;
        }
    }
}
