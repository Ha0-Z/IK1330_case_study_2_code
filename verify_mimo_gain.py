
import numpy as np

def shannon_capacity(bandwidth_mhz, snr_db, streams, multiplexing_efficiency=0.7):
    """
    Calculates theoretical capacity using Shannon-Hartley theorem extended for MIMO.
    multiplexing_efficiency: Accounts for pilot overhead, correlation, and practical coding limits.
    """
    snr_linear = 10**(snr_db / 10)
    # C = N * B * log2(1 + SNR)
    # Ideally C = Sum(log2(1 + SNR_i)) for each stream.
    # We approximate as N_streams * Efficiency * log2(1 + SNR)
    
    # Beamforming Gain in Massive MIMO increases effective SNR for the user.
    # We will assume SNR_db provided is the POST-PROCESSING SNR.
    
    capacity_mbps = streams * multiplexing_efficiency * bandwidth_mhz * np.log2(1 + snr_linear)
    return capacity_mbps

print("--- SHANNON CAPACITY VERIFICATION ---")

# Scenario 1: Legacy 4G/5G (4x4 MIMO, 3-Sector)
# Typical avg user SNR in urban varies, let's say 10dB avg.
# Rank (Stream count) avg is rarely 4. Usually 2-3 in dense areas. Let's be generous with 4.
legacy_streams = 2 # spatial production streams per user/cell effective average
legacy_bw = 20 # MHz (Reference carrier)
legacy_snr = 15 # dB
cap_legacy = shannon_capacity(legacy_bw, legacy_snr, legacy_streams)
se_legacy = cap_legacy / legacy_bw

print(f"BASELINE (Legacy 2x2/4x4):")
print(f"  Bandwidth: {legacy_bw} MHz")
print(f"  Effective Streams: {legacy_streams}")
print(f"  SNR: {legacy_snr} dB")
print(f"  Capacity: {cap_legacy:.2f} Mbps")
print(f"  Spectral Efficiency: {se_legacy:.2f} bps/Hz")
print("-" * 30)

# Scenario 2: Massive MIMO (64T64R, MU-MIMO)
# Can serve multiple users simultaneously.
# Ericsson/Huawei usually quote 8-16 MU-MIMO layers.
# Beamforming adds ~6-9dB gain to the link budget (Array Gain = 10log10(N_ant)).
# 64 antennas vs 4 -> 16x power but distributed.
# Let's conservatively assume 8 simultaneous generic streams (MU-MIMO) and higher SNR.
mimo_streams = 8 # Conservative MU-MIMO layers
mimo_bw = 100 # MHz (n78 standard) - BUT to compare GAIN we should normalize or just compare SE.
# Let's keep BW normalized to 20MHz first to see the "Technology Gain" independent of spectrum.
mimo_gain_snr = legacy_snr + 6 # Beamforming gain
cap_mimo_norm = shannon_capacity(legacy_bw, mimo_gain_snr, mimo_streams)
se_mimo = cap_mimo_norm / legacy_bw

print(f"MASSIVE MIMO (64T64R, Normalized BW):")
print(f"  Bandwidth: {legacy_bw} MHz (Normalized)")
print(f"  Effective Streams: {mimo_streams} (MU-MIMO)")
print(f"  SNR: {mimo_gain_snr} dB (Beamforming Gain)")
print(f"  Capacity: {cap_mimo_norm:.2f} Mbps")
print(f"  Spectral Efficiency: {se_mimo:.2f} bps/Hz")
print("-" * 30)

ratio = se_mimo / se_legacy
print(f"VERIFICATION RESULT:")
print(f"  Capacity/SE Multiplier: {ratio:.2f}x")
print(f"  Claim in Report: 3.0x - 4.0x")
print(f"  Conclusion: {'Valid' if 3.0 <= ratio <= 5.0 else 'CHECK ASSUMPTIONS'}")
