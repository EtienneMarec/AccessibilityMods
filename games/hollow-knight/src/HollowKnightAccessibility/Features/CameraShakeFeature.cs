using System;
using System.Collections.Generic;
using AccessibilityMods.HollowKnight.Core;
using HutongGames.PlayMaker;
using HutongGames.PlayMaker.Actions;

namespace AccessibilityMods.HollowKnight.Features
{
    /// <summary>
    /// motion.camera-shake: scales camera shake by "intensity" (0 = none, 1 = unchanged).
    ///
    /// Hollow Knight drives camera shake from one PlayMaker FSM, GameCameras.cameraShakeFSM.
    /// At intensity 0 that FSM is disabled (the approach of ScreenShakeService). Between 0
    /// and 1, the extents of the shake actions inside that FSM are scaled, keeping the
    /// original values so the change can be undone.
    /// </summary>
    public sealed class CameraShakeFeature : IFeature
    {
        public string Id => "motion.camera-shake";

        private readonly IModLog _log;
        private readonly Action<IFeature, Exception> _onFailure;

        // Original shake values, keyed by the FSM value object (variables can be shared
        // between actions, so each value is recorded and scaled only once).
        private readonly Dictionary<FsmVector3, UnityEngine.Vector3> _originals =
            new Dictionary<FsmVector3, UnityEngine.Vector3>();

        private PlayMakerFSM _scaledFsm;
        private bool _hooked;
        private bool _weDisabledFsm;
        private float _intensity = 1f;

        public CameraShakeFeature(IModLog log, Action<IFeature, Exception> onFailure)
        {
            _log = log;
            _onFailure = onFailure;
        }

        public void Apply(PlayerProfile profile)
        {
            bool enabled = profile.IsEnabled(Id);
            float intensity = enabled ? profile.GetFloat(Id, "intensity", 0f, 0f, 1f) : 1f;

            if (!enabled || intensity >= 1f)
            {
                _log.Info(Id + ": off");
                Disable();
                return;
            }

            _intensity = intensity;
            if (!_hooked)
            {
                // The game re-enables the FSM after cutscenes and transitions.
                On.GameCameras.ResumeCameraShake += OnResumeCameraShake;
                _hooked = true;
            }
            _log.Info(Id + ": intensity " + intensity.ToString("0.00", System.Globalization.CultureInfo.InvariantCulture));
            ApplyToFsm();
        }

        public void Disable()
        {
            if (_hooked)
            {
                On.GameCameras.ResumeCameraShake -= OnResumeCameraShake;
                _hooked = false;
            }
            _intensity = 1f;
            RestoreValues();
            PlayMakerFSM fsm = CurrentFsm();
            if (_weDisabledFsm && fsm != null)
            {
                fsm.enabled = true;
            }
            _weDisabledFsm = false;
        }

        private void OnResumeCameraShake(On.GameCameras.orig_ResumeCameraShake orig, GameCameras self)
        {
            orig(self);
            try
            {
                ApplyToFsm();
            }
            catch (Exception e)
            {
                _onFailure(this, e);
            }
        }

        private static PlayMakerFSM CurrentFsm()
        {
            GameCameras cameras = GameCameras.instance;
            return cameras != null ? cameras.cameraShakeFSM : null;
        }

        private void ApplyToFsm()
        {
            PlayMakerFSM fsm = CurrentFsm();
            if (fsm == null)
            {
                _log.Info(Id + ": camera shake FSM not found yet; will apply on the next profile load.");
                return;
            }

            if (_intensity <= 0f)
            {
                if (fsm.enabled)
                {
                    fsm.enabled = false;
                    _weDisabledFsm = true;
                    _log.Info(Id + ": disabled FSM '" + fsm.FsmName + "' on " + fsm.gameObject.name);
                }
                return;
            }

            if (_weDisabledFsm)
            {
                fsm.enabled = true;
                _weDisabledFsm = false;
            }
            ScaleValues(fsm);
        }

        private void ScaleValues(PlayMakerFSM fsm)
        {
            if (_scaledFsm != fsm)
            {
                // GameCameras was recreated: the old values belong to a destroyed object.
                _originals.Clear();
                _scaledFsm = fsm;
                RecordValues(fsm);
            }
            foreach (KeyValuePair<FsmVector3, UnityEngine.Vector3> entry in _originals)
            {
                entry.Key.Value = entry.Value * _intensity;
            }
        }

        private void RecordValues(PlayMakerFSM fsm)
        {
            var found = new Dictionary<string, int>();
            foreach (FsmState state in fsm.FsmStates)
            {
                foreach (FsmStateAction action in state.Actions)
                {
                    FsmVector3 value = ShakeValue(action);
                    if (value == null)
                    {
                        continue;
                    }
                    if (!_originals.ContainsKey(value))
                    {
                        _originals[value] = value.Value;
                    }
                    string type = action.GetType().Name;
                    found[type] = found.TryGetValue(type, out int n) ? n + 1 : 1;
                }
            }

            var parts = new List<string>();
            foreach (KeyValuePair<string, int> entry in found)
            {
                parts.Add(entry.Key + " x" + entry.Value);
            }
            _log.Info(Id + ": camera shake FSM has " + fsm.FsmStates.Length + " states; scaling "
                + _originals.Count + " values (" + (parts.Count > 0 ? string.Join(", ", parts.ToArray()) : "none found") + ")");
            if (_originals.Count == 0)
            {
                _log.Warn(Id + ": no shake actions found; partial intensities have no effect, only 0 works.");
            }
        }

        private static FsmVector3 ShakeValue(FsmStateAction action)
        {
            switch (action)
            {
                case ShakePositionV2 a: return a.Extents;
                case ShakePosition a: return a.extents;
                case iTweenShakePosition a: return a.vector;
                case iTweenShakeRotation a: return a.vector;
                default: return null;
            }
        }

        private void RestoreValues()
        {
            foreach (KeyValuePair<FsmVector3, UnityEngine.Vector3> entry in _originals)
            {
                if (entry.Key != null)
                {
                    entry.Key.Value = entry.Value;
                }
            }
        }
    }
}
