using System;
using System.IO;
using System.Net;

namespace Melvor2Bridge;

internal static class MacBridge
{
    private static readonly string Key = Environment.GetEnvironmentVariable("MELVOR2_LOCAL_KEY");
    public static readonly int Port = Environment.GetEnvironmentVariable("MELVOR2_SMOKE_TEST") == "1" ? 17819 : 17817;
    public static readonly string DataFolder = Port == 17819
        ? Environment.GetEnvironmentVariable("MELVOR2_TEST_DIR") ?? throw new InvalidOperationException("Missing test directory")
        : Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.UserProfile),
            "Library", "Application Support", "Games By Malcs", "Melvor Idle 2");

    public static bool Allow(HttpListenerRequest request, string path)
    {
        string host = "127.0.0.1:" + Port;
        string origin = request.Headers["Origin"];
        if (request.Headers["Host"] != host || (origin != null && origin != "http://" + host))
            return false;

        bool controls = path is "/plan/pause" or "/plan/resume" or "/plan/skip" or "/plan/cancel";
        bool writes = controls || path is "/op" or "/start" or "/stop" or "/plan/set";
        if (!writes)
            return request.HttpMethod == "GET" && path is not ("/dump" or "/probe");

        if (request.HttpMethod != "POST") return false;
        if (!string.IsNullOrEmpty(Key) && request.Headers["X-Melvor-Key"] == Key) return true;
        return controls && origin == "http://" + host && request.Headers["X-Melvor-Dashboard"] == "1";
    }
}
