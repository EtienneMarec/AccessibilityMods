using System;
using System.Runtime.InteropServices;

namespace AccessibilityMods.HollowKnight.Speech
{
    /// <summary>
    /// Minimal P/Invoke binding to the Prism C API (https://github.com/ethindp/prism, MPL-2.0),
    /// version 0.18.4, include/prism.h. The official .NET binding (Prismatoid) targets
    /// net8.0+ only and cannot load in Unity Mono, hence this binding.
    /// </summary>
    internal static class PrismNative
    {
        private const string Lib = "prism";

        public const ulong BackendIsScreenReader = 1UL << 56;
        public const ulong BackendIsSpeechEngine = 1UL << 57;

        [StructLayout(LayoutKind.Sequential)]
        public struct PrismConfig
        {
            public byte Version;
            public IntPtr Registry;
            public IntPtr AvailabilityCallback;
            public IntPtr AvailabilityUserdata;
            public uint AvailabilityPollIntervalMs;
            public uint AvailabilityDebounceSamples;
            public uint AvailabilityBackoffMaxMs;
            [MarshalAs(UnmanagedType.U1)] public bool AvailabilityAutoPowerManage;
            public IntPtr AvailabilityBaselineCallback;
        }

        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern PrismConfig prism_config_init();

        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern IntPtr prism_init(ref PrismConfig cfg);

        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern void prism_shutdown(IntPtr ctx);

        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern IntPtr prism_registry_create_best(IntPtr ctx);

        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern void prism_backend_free(IntPtr backend);

        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern IntPtr prism_backend_name(IntPtr backend);

        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern ulong prism_backend_get_features(IntPtr backend);

        /// <summary>text is a null-terminated UTF-8 string.</summary>
        [DllImport(Lib, CallingConvention = CallingConvention.Cdecl)]
        public static extern int prism_backend_output(IntPtr backend, byte[] text, [MarshalAs(UnmanagedType.U1)] bool interrupt);
    }
}
