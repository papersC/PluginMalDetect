"""Mapping of the 55 CIC-MalMem-2022 features to the nine Volatility plugins (paper Table 1)."""

PLUGIN_FEATURES = {
    "psxview": [
        "psxview.not_in_pslist", "psxview.not_in_eprocess_pool", "psxview.not_in_ethread_pool",
        "psxview.not_in_pspcid_list", "psxview.not_in_csrss_handles", "psxview.not_in_session",
        "psxview.not_in_deskthrd", "psxview.not_in_pslist_false_avg",
        "psxview.not_in_eprocess_pool_false_avg", "psxview.not_in_ethread_pool_false_avg",
        "psxview.not_in_pspcid_list_false_avg", "psxview.not_in_csrss_handles_false_avg",
        "psxview.not_in_session_false_avg", "psxview.not_in_deskthrd_false_avg",
    ],
    "handles": [
        "handles.nhandles", "handles.avg_handles_per_proc", "handles.nport", "handles.nfile",
        "handles.nevent", "handles.ndesktop", "handles.nkey", "handles.nthread",
        "handles.ndirectory", "handles.nsemaphore", "handles.ntimer", "handles.nsection",
        "handles.nmutant",
    ],
    "svcscan": [
        "svcscan.nservices", "svcscan.kernel_drivers", "svcscan.fs_drivers",
        "svcscan.process_services", "svcscan.shared_process_services",
        "svcscan.interactive_process_services", "svcscan.nactive",
    ],
    "ldrmodules": [
        "ldrmodules.not_in_load", "ldrmodules.not_in_init", "ldrmodules.not_in_mem",
        "ldrmodules.not_in_load_avg", "ldrmodules.not_in_init_avg", "ldrmodules.not_in_mem_avg",
    ],
    "pslist": [
        "pslist.nproc", "pslist.nppid", "pslist.avg_threads", "pslist.nprocs64bit",
        "pslist.avg_handlers",
    ],
    "malfind": [
        "malfind.ninjections", "malfind.commitCharge", "malfind.protection",
        "malfind.uniqueInjections",
    ],
    "callbacks": ["callbacks.ncallbacks", "callbacks.nanonymous", "callbacks.ngeneric"],
    "dlllist": ["dlllist.ndlls", "dlllist.avg_dlls_per_proc"],
    "modules": ["modules.nmodules"],
}

# Order used in the paper's tables and figures (baseline first, then by feature count).
FEATURE_SET_ORDER = ["all"] + list(PLUGIN_FEATURES)


def all_features():
    return [f for fs in PLUGIN_FEATURES.values() for f in fs]


def feature_set(name):
    return all_features() if name == "all" else list(PLUGIN_FEATURES[name])


assert len(all_features()) == 55
