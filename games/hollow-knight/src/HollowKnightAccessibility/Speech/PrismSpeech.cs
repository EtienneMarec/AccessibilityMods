using System;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using AccessibilityMods.HollowKnight.Core;

namespace AccessibilityMods.HollowKnight.Speech
{
    /// <summary>
    /// ISpeech through Prism: the player's screen reader if one is running, otherwise the
    /// system speech engine. If Prism cannot load, Create returns null and the mod stays silent.
    /// </summary>
    public sealed class PrismSpeech : ISpeech
    {
        private readonly IntPtr _context;
        private readonly IntPtr _backend;

        public bool IsScreenReader { get; }
        public string BackendName { get; }

        private PrismSpeech(IntPtr context, IntPtr backend)
        {
            _context = context;
            _backend = backend;
            ulong features = PrismNative.prism_backend_get_features(backend);
            IsScreenReader = (features & PrismNative.BackendIsScreenReader) != 0;
            BackendName = Utf8(PrismNative.prism_backend_name(backend)) ?? "unknown";
        }

        /// <summary>Loads the native library from the mod folder and picks the best backend.</summary>
        public static PrismSpeech Create(string modDirectory, IModLog log)
        {
            try
            {
                if (!NativeLibrary.Preload(modDirectory, log))
                {
                    return null;
                }
                PrismNative.PrismConfig config = PrismNative.prism_config_init();
                IntPtr context = PrismNative.prism_init(ref config);
                if (context == IntPtr.Zero)
                {
                    log.Warn("Speech: prism_init failed; speech is off.");
                    return null;
                }
                IntPtr backend = PrismNative.prism_registry_create_best(context);
                if (backend == IntPtr.Zero)
                {
                    log.Warn("Speech: no speech backend available; speech is off.");
                    PrismNative.prism_shutdown(context);
                    return null;
                }
                // The backend is kept for the whole session: some backends stop speaking when freed.
                return new PrismSpeech(context, backend);
            }
            catch (Exception e)
            {
                log.Warn("Speech: Prism could not be loaded (" + e.GetType().Name + ": " + e.Message + "); speech is off.");
                return null;
            }
        }

        public void Output(string text, bool interrupt)
        {
            if (string.IsNullOrEmpty(text))
            {
                return;
            }
            byte[] bytes = Encoding.UTF8.GetBytes(text + "\0");
            PrismNative.prism_backend_output(_backend, bytes, interrupt);
        }

        private static string Utf8(IntPtr ptr)
        {
            if (ptr == IntPtr.Zero)
            {
                return null;
            }
            int length = 0;
            while (Marshal.ReadByte(ptr, length) != 0)
            {
                length++;
            }
            byte[] bytes = new byte[length];
            Marshal.Copy(ptr, bytes, 0, length);
            return Encoding.UTF8.GetString(bytes);
        }

        /// <summary>
        /// Loads the Prism library from the mod folder before the first P/Invoke, so the
        /// runtime finds it there. One backend per OS (hard rule 7); only Windows is written
        /// for the first test, Linux and macOS (dlopen) come next.
        /// </summary>
        private static class NativeLibrary
        {
            [DllImport("kernel32", SetLastError = true, CharSet = CharSet.Unicode)]
            private static extern IntPtr LoadLibraryW(string path);

            public static bool Preload(string modDirectory, IModLog log)
            {
                PlatformID platform = Environment.OSVersion.Platform;
                if (platform != PlatformID.Win32NT)
                {
                    log.Warn("Speech: loading Prism on this system is not written yet; speech is off.");
                    return false;
                }
                // In a subfolder: the Modding API tries to load every *.dll at the top of a mod folder as a mod.
                string path = Path.Combine(Path.Combine(modDirectory, "native"), "prism.dll");
                if (!File.Exists(path))
                {
                    log.Warn("Speech: " + path + " not found; speech is off.");
                    return false;
                }
                if (LoadLibraryW(path) == IntPtr.Zero)
                {
                    log.Warn("Speech: could not load " + path + " (Windows error " + Marshal.GetLastWin32Error() + "); speech is off.");
                    return false;
                }
                return true;
            }
        }
    }
}
