using System;
using System.IO;
using Newtonsoft.Json.Linq;
using UnityEngine;

namespace AccessibilityMods.HollowKnight.Core
{
    /// <summary>
    /// The shared player profile (docs/architecture.md): settings keyed by feature ID.
    /// Reads &lt;config&gt;/AccessibilityMods/profile.json, then applies per-game overrides
    /// from &lt;config&gt;/AccessibilityMods/games/&lt;game-id&gt;.json. A missing or broken file
    /// means "no settings": every feature stays off.
    /// </summary>
    public sealed class PlayerProfile
    {
        private readonly JObject _settings;

        private PlayerProfile(JObject settings)
        {
            _settings = settings;
        }

        public static string ConfigRoot()
        {
            // Hollow Knight has native Windows, Linux and macOS builds, so no Wine/Proton
            // detection is needed here (see the Proton caveat in docs/architecture.md).
            string root;
            if (Application.platform == RuntimePlatform.OSXPlayer)
            {
                string home = Environment.GetEnvironmentVariable("HOME") ?? "";
                root = Path.Combine(Path.Combine(home, "Library"), "Application Support");
            }
            else
            {
                // %APPDATA% on Windows; $XDG_CONFIG_HOME or ~/.config on Linux (Mono).
                root = Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData);
            }
            return Path.Combine(root, "AccessibilityMods");
        }

        public static PlayerProfile Load(string gameId, IModLog log)
        {
            string root = ConfigRoot();
            JObject merged = ReadObject(Path.Combine(root, "profile.json"), log) ?? new JObject();
            JObject overrides = ReadObject(Path.Combine(Path.Combine(root, "games"), gameId + ".json"), log);
            if (overrides != null)
            {
                foreach (JProperty feature in overrides.Properties())
                {
                    if (merged[feature.Name] is JObject existing && feature.Value is JObject patch)
                    {
                        existing.Merge(patch);
                    }
                    else
                    {
                        merged[feature.Name] = feature.Value.DeepClone();
                    }
                }
            }
            return new PlayerProfile(merged);
        }

        private static JObject ReadObject(string path, IModLog log)
        {
            if (!File.Exists(path))
            {
                log.Info("Profile: no file at " + path);
                return null;
            }
            try
            {
                JObject result = JObject.Parse(File.ReadAllText(path));
                log.Info("Profile: read " + path + " (" + result.Count + " entries)");
                return result;
            }
            catch (Exception e)
            {
                log.Warn("Could not read " + path + ": " + e.Message + ". Ignoring it.");
                return null;
            }
        }

        /// <summary>Every feature is off unless the profile says otherwise (hard rule 5).</summary>
        public bool IsEnabled(string featureId)
        {
            return GetBool(featureId, "enabled", false);
        }

        public bool GetBool(string featureId, string param, bool fallback)
        {
            JToken token = Param(featureId, param);
            return token != null && token.Type == JTokenType.Boolean ? token.Value<bool>() : fallback;
        }

        public float GetFloat(string featureId, string param, float fallback, float min, float max)
        {
            JToken token = Param(featureId, param);
            if (token == null || (token.Type != JTokenType.Float && token.Type != JTokenType.Integer))
            {
                return fallback;
            }
            return Mathf.Clamp(token.Value<float>(), min, max);
        }

        private JToken Param(string featureId, string param)
        {
            return (_settings[featureId] as JObject)?[param];
        }
    }
}
