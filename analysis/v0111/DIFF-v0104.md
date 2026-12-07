# Summary differences: `research/analysis/v0104/summary.json` → `research/analysis/v0111/summary.json`

2082 leaves equal; 1185 changed, 39 added, 68 removed (exact).

| Kind | Key | Old | New |
|---|---|---|---|
| changed | `batch_sizes.crash.file-mix.batches` | 1965 | 1915 |
| changed | `batch_sizes.crash.hdfs.batches` | 474 | 457 |
| changed | `batch_sizes.crash.power-loss.batches` | 1963 | 1904 |
| changed | `batch_sizes.crash.spool-mix.batches` | 737 | 706 |
| changed | `batch_sizes.kafka_rq1.hdfs-p4.batches` | 474 | 463 |
| changed | `batch_sizes.kafka_rq1.hdfs-p4.batches_over_setting` | 51 | 75 |
| changed | `batch_sizes.kafka_rq1.hdfs-p4.median_mib` | 3.217 | 3.748 |
| changed | `batch_sizes.kafka_rq1.ssh-p1.batches` | 144 | 139 |
| changed | `batch_sizes.kafka_rq1.ssh-p1.batches_over_setting` | 134 | 131 |
| changed | `batch_sizes.kafka_rq4_vtop.vtop-hdfs-p4-kill.batches` | 388 | 381 |
| changed | `batch_sizes.kafka_rq4_vtop.vtop-hdfs-p4-kill.batches_over_setting` | 18 | 33 |
| changed | `batch_sizes.kafka_rq4_vtop.vtop-hdfs-p4-kill.median_mib` | 3.493 | 3.527 |
| expected | `generated_from_commit` | "eb15ebf" | "04b00f0" |
| expected | `result_set` | "v0104" | "v0111" |
| changed | `rq1_crash.file-mix.final_drain_s_median_ci` | [9.5125, 8.528, 13.549] | [1.1985000000000001, 1.1019999999999999, 2.3834999999999997] |
| changed | `rq1_crash.file-mix.first_commit_after_restart_s_median_ci` | [0.130560040473938, 0.11528730392456055, 0.14769256114959717] | [0.05475497245788574, 0.03393197059631348, 0.07622623443603516] |
| changed | `rq1_crash.file-mix.manifests` | 1987 | 2058 |
| changed | `rq1_crash.hdfs.final_drain_s_median_ci` | [13.406, 11.391, 15.271] | [2.073, 1.059, 3.011] |
| changed | `rq1_crash.hdfs.first_commit_after_restart_s_median_ci` | [0.25030362606048584, 0.19709300994873047, 0.27583205699920654] | [0.11486184597015381, 0.030353069305419922, 0.13720703125] |
| changed | `rq1_crash.hdfs.manifests` | 479 | 481 |
| changed | `rq1_crash.kafka-hdfs-p4.final_drain_s_median_ci` | [11.823, 7.4845, 13.3825] | [6.452500000000001, 4.284, 9.74] |
| changed | `rq1_crash.kafka-hdfs-p4.first_commit_after_restart_s_median_ci` | [NaN, NaN, NaN] | [NaN, NaN, NaN] |
| changed | `rq1_crash.kafka-hdfs-p4.manifests` | 475 | 481 |
| changed | `rq1_crash.kafka-ssh-p1.final_drain_s_median_ci` | [0.002, 0.002, 0.002] | [0.0015, 0.001, 0.015] |
| changed | `rq1_crash.kafka-ssh-p1.first_commit_after_restart_s_median_ci` | [NaN, NaN, NaN] | [NaN, NaN, NaN] |
| changed | `rq1_crash.kafka-ssh-p1.kills` | 21 | 18 |
| changed | `rq1_crash.kafka-ssh-p1.manifests` | 145 | 144 |
| changed | `rq1_crash.kafka-ssh-p1.outages` | 6 | 2 |
| changed | `rq1_crash.power-loss.final_drain_s_median_ci` | [7.7855, 7.166, 10.583] | [1.2985, 1.157, 1.817] |
| changed | `rq1_crash.power-loss.first_commit_after_restart_s_median_ci` | [0.11943817138671875, 0.11119985580444336, 0.1315479278564453] | [0.03425717353820801, 0.03287506103515625, 0.06026911735534668] |
| changed | `rq1_crash.power-loss.manifests` | 1988 | 2060 |
| changed | `rq1_crash.power-loss.power_cut_dropped_commits_total` | 408 | 467 |
| changed | `rq1_crash.power-loss.power_cuts_dropping_commits` | 47 | 53 |
| changed | `rq1_crash.power-loss.power_cuts_empty_wal` | 1 | 0 |
| changed | `rq1_crash.spool-mix.final_drain_s_median_ci` | [1.0835, 0.058, 1.107] | [0.002, 0.002, 0.055] |
| changed | `rq1_crash.spool-mix.first_commit_after_restart_s_median_ci` | [0.0746309757232666, 0.07266998291015625, 0.0805971622467041] | [0.0499880313873291, 0.03375887870788574, 0.06989002227783203] |
| changed | `rq1_crash.spool-mix.kills` | 78 | 66 |
| changed | `rq1_crash.spool-mix.manifests` | 751 | 803 |
| changed | `rq1_crash.spool-mix.outages` | 10 | 6 |
| changed | `rq2_norecheck.patched_source_sha256` | "8d27211f5279285308e6b20519198333499be35f324b0b82d3fd0c875f141ef7" | "fad290f63fb25d9357ba37d292c3b898154789002cbd9f360a98cbe4687b2fac" |
| changed | `rq3.batch_sweep.datasets.bgl.1` | [36.72, 36.31, 37.22] | [48.17, 47.83, 48.84] |
| changed | `rq3.batch_sweep.datasets.bgl.16` | [229.1, 226.99, 245.17] | [389.47, 349.54, 452.38] |
| changed | `rq3.batch_sweep.datasets.bgl.4` | [111.04, 110.22, 115.09] | [182.75, 177.0, 185.8] |
| changed | `rq3.batch_sweep.datasets.bgl.64` | [310.57, 302.15, 324.35] | [476.23, 360.8, 497.68] |
| changed | `rq3.batch_sweep.datasets.hdfs.1` | [36.51, 36.21, 36.84] | [48.61, 48.53, 49.5] |
| changed | `rq3.batch_sweep.datasets.hdfs.16` | [228.59, 226.14, 234.93] | [449.33, 418.17, 457.52] |
| changed | `rq3.batch_sweep.datasets.hdfs.4` | [108.96, 106.63, 111.77] | [185.93, 176.7, 189.91] |
| changed | `rq3.batch_sweep.datasets.hdfs.64` | [311.31, 307.65, 320.15] | [460.73, 415.31, 502.42] |
| changed | `rq3.batch_sweep.manifest_overhead_pct.1` | [2.185977334287728, 2.1859684967535538, 2.185977334287728] | [2.185977334287728, 2.185972915520641, 2.185977334287728] |
| changed | `rq3.cpu_s_per_gib.bgl|blake3` | [3.8131461086868956, 3.665127990344574, 3.9992342847971054] | [3.6636109671697623, 3.627346889371888, 3.732743880421886] |
| changed | `rq3.cpu_s_per_gib.bgl|sha256` | [3.8174804606149286, 3.663827684766164, 3.8876247226502603] | [3.6764695445562596, 3.6227235806486524, 3.7417015410731542] |
| changed | `rq3.cpu_s_per_gib.bgl|sha256+mac` | [3.9116803758508425, 3.6883167731595496, 4.005302377496352] | [3.6586987016513253, 3.616149813557803, 3.8221760085369647] |
| changed | `rq3.cpu_s_per_gib.bgl|sha256-batch1` | [6.318040327095878, 5.954532678731524, 6.5285453524006725] | [10.382362130012277, 10.342919527467178, 10.871421505891984] |
| changed | `rq3.cpu_s_per_gib.bgl|sha256-batch16` | [3.0456046214310795, 2.888990038431493, 3.0977613229650744] | [3.9553850911251733, 3.5892768316039994, 4.018522150876852] |
| changed | `rq3.cpu_s_per_gib.bgl|sha256-batch4` | [3.7496478529412145, 3.524261552683506, 3.784756103558281] | [5.57412105784784, 5.40378102707615, 6.1325300645760725] |
| changed | `rq3.cpu_s_per_gib.bgl|sha256-batch64` | [2.956750406906406, 2.7900223360747427, 3.004428278114767] | [3.3104335242338863, 3.2472964644822073, 3.9035173463863804] |
| changed | `rq3.cpu_s_per_gib.bgl|sha256-nocomp` | [4.437653982317628, 4.3300175761048125, 4.705516931470058] | [3.254375905964661, 3.1716620233380346, 3.3073272386854624] |
| changed | `rq3.cpu_s_per_gib.bgl|size-only` | [3.659782289633333, 3.5080077329533834, 3.967665754921266] | [3.3391124861577035, 3.299164209221001, 3.448699350738134] |
| changed | `rq3.cpu_s_per_gib.hdfs|blake3` | [3.738301915282218, 3.6764828395878704, 3.843601881861197] | [3.6270139699898625, 3.6028919421047263, 3.7035308116170427] |
| changed | `rq3.cpu_s_per_gib.hdfs|sha256` | [3.7976713633210926, 3.674169302357703, 3.9325369747973684] | [3.620447606968944, 3.570502420882372, 3.6609004858905614] |
| changed | `rq3.cpu_s_per_gib.hdfs|sha256+mac` | [3.7222092224900187, 3.673454827624856, 3.7918534976393463] | [3.620583697394248, 3.565160871689189, 3.7451404591537445] |
| changed | `rq3.cpu_s_per_gib.hdfs|sha256-batch1` | [6.513764071538554, 6.183404564113066, 6.573099496971103] | [10.50216616592322, 10.43194350646635, 10.82817077973898] |
| changed | `rq3.cpu_s_per_gib.hdfs|sha256-batch16` | [3.080270686330996, 2.9795637716060277, 3.1165387846745154] | [3.6417117359226956, 3.5582883052113368, 3.718670871432114] |
| changed | `rq3.cpu_s_per_gib.hdfs|sha256-batch4` | [3.7955619617288807, 3.71445206824769, 3.86238236055315] | [5.546705509328249, 5.409458315409153, 5.897954897037902] |
| changed | `rq3.cpu_s_per_gib.hdfs|sha256-batch64` | [2.883551976554048, 2.847488013848485, 2.968812628007011] | [3.3344195555862375, 3.1914565638043735, 3.6050353663032646] |
| changed | `rq3.cpu_s_per_gib.hdfs|sha256-nocomp` | [4.6186028313612155, 4.498434985817774, 4.745064859074969] | [3.245382394831088, 3.2243564241216185, 3.3864741432650223] |
| changed | `rq3.cpu_s_per_gib.hdfs|size-only` | [3.6698824539606263, 3.6204816295752704, 3.801515917835931] | [3.3337731260660437, 3.281752560993585, 3.421177201717545] |
| changed | `rq3.cpu_s_per_gib.ssh|blake3` | [3.8412948300410146, 3.6833432436544054, 3.896139130869698] | [3.704549706641496, 3.650436663157195, 4.257380258994629] |
| changed | `rq3.cpu_s_per_gib.ssh|sha256` | [3.885170270703962, 3.7754816690465938, 4.02191539410348] | [3.7659753235696223, 3.7338000004167946, 4.025571680825392] |
| changed | `rq3.cpu_s_per_gib.ssh|sha256+mac` | [3.864695065061253, 3.7498876619932084, 3.989740070950652] | [3.776944183735359, 3.694312103820142, 3.900526674935993] |
| changed | `rq3.cpu_s_per_gib.ssh|sha256-nocomp` | [4.965237368356842, 4.8613988254545335, 5.28699059988512] | [3.7191748535291453, 3.678224442243728, 3.8244759111202185] |
| changed | `rq3.cpu_s_per_gib.ssh|size-only` | [3.5707296126195076, 3.454459694862698, 3.733800000416794] | [3.537823032122297, 3.4990663928700276, 4.184254524556384] |
| changed | `rq3.mac_drop_vs_sha256_ci.bgl` | [1.2, -4.3, 7.6] | [-1.7, -6.4, 7.8] |
| changed | `rq3.mac_drop_vs_sha256_ci.hdfs` | [-2.2, -6.0, 1.0] | [-2.0, -5.3, 5.7] |
| changed | `rq3.mac_drop_vs_sha256_ci.ssh` | [-2.8, -6.8, 2.7] | [-1.0, -12.0, 10.2] |
| changed | `rq3.max_rss_mib.bgl|blake3` | [174.7, 174.0, 174.8] | [306.6, 286.1, 311.75] |
| changed | `rq3.max_rss_mib.bgl|sha256` | [174.35000000000002, 173.55, 174.60000000000002] | [297.15, 282.45375, 304.1] |
| changed | `rq3.max_rss_mib.bgl|sha256+mac` | [174.2, 173.45, 174.7] | [301.75, 288.1, 311.95] |
| changed | `rq3.max_rss_mib.bgl|sha256-batch1` | [39.6, 39.2, 39.8] | [95.7, 93.7, 100.4] |
| changed | `rq3.max_rss_mib.bgl|sha256-batch16` | [174.2, 171.6, 174.6] | [278.6, 265.9, 304.6] |
| changed | `rq3.max_rss_mib.bgl|sha256-batch4` | [78.3, 77.1, 78.4] | [204.2, 201.0, 209.0] |
| changed | `rq3.max_rss_mib.bgl|sha256-batch64` | [389.9, 389.7, 393.8] | [483.7, 481.7, 496.2] |
| changed | `rq3.max_rss_mib.bgl|sha256-nocomp` | [170.95, 170.0, 171.65] | [239.05, 232.0, 251.9] |
| changed | `rq3.max_rss_mib.bgl|size-only` | [172.35000000000002, 172.05, 173.6] | [261.55, 241.9, 265.4] |
| changed | `rq3.max_rss_mib.hdfs|blake3` | [115.3, 114.95, 115.4] | [214.35, 208.35, 226.3] |
| changed | `rq3.max_rss_mib.hdfs|sha256` | [115.15, 114.8, 115.30000000000001] | [215.9, 209.5, 222.4] |
| changed | `rq3.max_rss_mib.hdfs|sha256+mac` | [115.1, 114.6, 115.30000000000001] | [214.65, 211.8, 219.85] |
| changed | `rq3.max_rss_mib.hdfs|sha256-batch1` | [30.3, 30.0, 30.4] | [68.7, 64.8, 69.8] |
| changed | `rq3.max_rss_mib.hdfs|sha256-batch16` | [114.1, 113.1, 115.0] | [220.1, 206.8, 232.8] |
| changed | `rq3.max_rss_mib.hdfs|sha256-batch4` | [50.8, 50.6, 52.2] | [150.2, 149.7, 151.9] |
| changed | `rq3.max_rss_mib.hdfs|sha256-batch64` | [617.6, 617.5, 620.0] | [702.4, 604.0, 780.3] |
| changed | `rq3.max_rss_mib.hdfs|sha256-nocomp` | [114.6, 114.1, 114.65] | [187.3, 179.9, 189.2] |
| changed | `rq3.max_rss_mib.hdfs|size-only` | [113.5, 112.85, 113.55] | [179.05, 173.7, 184.4] |
| changed | `rq3.max_rss_mib.ssh|blake3` | [84.9, 84.4, 85.5] | [112.65, 108.19999999999999, 121.6574999999999] |
| changed | `rq3.max_rss_mib.ssh|sha256` | [84.1, 84.0, 84.9] | [114.15, 109.8, 128.15] |
| changed | `rq3.max_rss_mib.ssh|sha256+mac` | [85.25, 84.0, 85.55] | [122.35, 114.0, 129.6] |
| changed | `rq3.max_rss_mib.ssh|sha256-nocomp` | [84.9, 83.9, 85.7] | [111.4, 108.1, 115.2] |
| changed | `rq3.max_rss_mib.ssh|size-only` | [82.9, 82.85, 83.0] | [104.95, 99.5, 125.0] |
| changed | `rq3.stage_mean_ms_per_batch.bgl|blake3.checksum_ms` | 0.2962962962962963 | 0.37037037037037035 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|blake3.compress_ms` | 18.562962962962963 | 19.94814814814815 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|blake3.manifest_upload_ms` | 10.303703703703704 | 7.6 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|blake3.object_upload_ms` | 13.251851851851852 | 8.651851851851852 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|blake3.state_write_ms` | 1.037037037037037 | 0.8962962962962963 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|blake3.verify_ms` | 0.4444444444444444 | 0.8296296296296296 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256.checksum_ms` | 0.014814814814814815 | 0.007407407407407408 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256.compress_ms` | 18.474074074074075 | 19.2 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256.manifest_upload_ms` | 10.74074074074074 | 9.762962962962963 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256.object_upload_ms` | 13.185185185185185 | 10.674074074074074 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256.state_write_ms` | 1.0148148148148148 | 0.8888888888888888 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256.verify_ms` | 0.05185185185185185 | 0.42962962962962964 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256+mac.checksum_ms` | 0.007407407407407408 | 0.014814814814814815 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256+mac.compress_ms` | 18.666666666666668 | 20.16296296296296 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256+mac.manifest_upload_ms` | 9.518518518518519 | 7.866666666666666 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256+mac.object_upload_ms` | 12.007407407407408 | 8.925925925925926 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256+mac.state_write_ms` | 1.0222222222222221 | 0.9703703703703703 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256+mac.verify_ms` | 0.2074074074074074 | 0.6518518518518519 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256-nocomp.checksum_ms` | 5.925925925925926 | 5.9037037037037035 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256-nocomp.compress_ms` | 8.22962962962963 | 1.037037037037037 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256-nocomp.manifest_upload_ms` | 10.014814814814814 | 8.25925925925926 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256-nocomp.object_upload_ms` | 19.674074074074074 | 12.214814814814815 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256-nocomp.state_write_ms` | 1.0148148148148148 | 0.8962962962962963 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|sha256-nocomp.verify_ms` | 5.977777777777778 | 5.992592592592593 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|size-only.compress_ms` | 18.822222222222223 | 19.474074074074075 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|size-only.manifest_upload_ms` | 7.2 | 5.9037037037037035 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|size-only.object_upload_ms` | 10.481481481481481 | 7.896296296296296 |
| changed | `rq3.stage_mean_ms_per_batch.bgl|size-only.state_write_ms` | 1.0074074074074073 | 0.7925925925925926 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|blake3.checksum_ms` | 0.17192982456140352 | 0.17894736842105263 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|blake3.compress_ms` | 18.266666666666666 | 18.919298245614034 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|blake3.manifest_upload_ms` | 10.389473684210527 | 8.971929824561403 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|blake3.object_upload_ms` | 12.992982456140352 | 9.8 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|blake3.state_write_ms` | 1.0315789473684212 | 0.887719298245614 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|blake3.verify_ms` | 0.3157894736842105 | 0.8807017543859649 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256.checksum_ms` | 0.02456140350877193 | 0.056140350877192984 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256.compress_ms` | 18.2140350877193 | 19.396491228070175 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256.manifest_upload_ms` | 10.350877192982455 | 7.88421052631579 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256.object_upload_ms` | 13.04561403508772 | 9.147368421052631 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256.state_write_ms` | 1.0105263157894737 | 0.9228070175438596 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256.verify_ms` | 0.09473684210526316 | 0.39649122807017545 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256+mac.checksum_ms` | 0.021052631578947368 | 0.06666666666666667 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256+mac.compress_ms` | 18.294736842105262 | 19.140350877192983 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256+mac.manifest_upload_ms` | 10.466666666666667 | 8.319298245614036 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256+mac.object_upload_ms` | 12.624561403508771 | 9.466666666666667 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256+mac.state_write_ms` | 1.0140350877192983 | 0.9719298245614035 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256+mac.verify_ms` | 0.12631578947368421 | 0.6631578947368421 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256-nocomp.checksum_ms` | 5.978947368421053 | 5.954385964912281 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256-nocomp.compress_ms` | 8.48421052631579 | 1.1719298245614036 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256-nocomp.manifest_upload_ms` | 10.280701754385966 | 7.705263157894737 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256-nocomp.object_upload_ms` | 19.519298245614035 | 12.771929824561404 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256-nocomp.state_write_ms` | 1.0175438596491229 | 0.9122807017543859 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|sha256-nocomp.verify_ms` | 5.982456140350878 | 6.03859649122807 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|size-only.compress_ms` | 18.442105263157895 | 19.308771929824562 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|size-only.manifest_upload_ms` | 7.2 | 5.996491228070176 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|size-only.object_upload_ms` | 10.228070175438596 | 7.96140350877193 |
| changed | `rq3.stage_mean_ms_per_batch.hdfs|size-only.state_write_ms` | 1.0315789473684212 | 0.8210526315789474 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|blake3.compress_ms` | 13.066666666666666 | 14.4 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|blake3.manifest_upload_ms` | 10.6 | 7.266666666666667 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|blake3.object_upload_ms` | 14.333333333333334 | 9.333333333333334 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|blake3.state_write_ms` | 1.0 | 0.7333333333333333 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|blake3.verify_ms` | 0.06666666666666667 | 0.4 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256.compress_ms` | 13.266666666666667 | 13.466666666666667 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256.manifest_upload_ms` | 8.733333333333333 | 7.866666666666666 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256.object_upload_ms` | 12.866666666666667 | 9.2 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256.state_write_ms` | 1.0 | 0.5333333333333333 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256+mac.compress_ms` | 13.333333333333334 | 14.2 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256+mac.manifest_upload_ms` | 8.466666666666667 | 7.866666666666666 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256+mac.object_upload_ms` | 12.8 | 9.2 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256+mac.state_write_ms` | 1.0 | 0.9333333333333333 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256+mac.verify_ms` | 0.0 | 0.26666666666666666 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256-nocomp.checksum_ms` | 5.333333333333333 | 5.2 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256-nocomp.compress_ms` | 8.066666666666666 | 1.4666666666666666 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256-nocomp.manifest_upload_ms` | 10.533333333333333 | 7.2 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256-nocomp.object_upload_ms` | 20.333333333333332 | 10.733333333333333 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256-nocomp.state_write_ms` | 1.2 | 0.9333333333333333 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|sha256-nocomp.verify_ms` | 5.666666666666667 | 5.333333333333333 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|size-only.compress_ms` | 13.0 | 14.0 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|size-only.manifest_upload_ms` | 7.333333333333333 | 6.8 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|size-only.object_upload_ms` | 15.8 | 9.933333333333334 |
| changed | `rq3.stage_mean_ms_per_batch.ssh|size-only.state_write_ms` | 1.0 | 0.7333333333333333 |
| changed | `rq3.throughput_drop_vs_size_only_ci.bgl.blake3` | [10.7, 3.7, 16.7] | [6.7, 1.8, 10.3] |
| changed | `rq3.throughput_drop_vs_size_only_ci.bgl.sha256` | [10.0, 1.6, 14.8] | [10.2, 4.8, 14.5] |
| changed | `rq3.throughput_drop_vs_size_only_ci.bgl.sha256+mac` | [11.1, 3.8, 16.5] | [8.7, 3.8, 17.1] |
| changed | `rq3.throughput_drop_vs_size_only_ci.bgl.sha256-nocomp` | [18.2, 11.5, 23.4] | [8.8, 3.4, 17.5] |
| changed | `rq3.throughput_drop_vs_size_only_ci.hdfs.blake3` | [9.2, 6.1, 11.0] | [8.6, 2.1, 12.1] |
| changed | `rq3.throughput_drop_vs_size_only_ci.hdfs.sha256` | [10.2, 6.3, 13.3] | [9.9, 2.8, 13.3] |
| changed | `rq3.throughput_drop_vs_size_only_ci.hdfs.sha256+mac` | [8.2, 4.7, 10.8] | [8.1, 1.5, 15.7] |
| changed | `rq3.throughput_drop_vs_size_only_ci.hdfs.sha256-nocomp` | [19.6, 16.4, 22.5] | [10.1, 1.3, 15.9] |
| changed | `rq3.throughput_drop_vs_size_only_ci.ssh.blake3` | [8.0, 3.7, 13.0] | [8.0, -6.6, 22.5] |
| changed | `rq3.throughput_drop_vs_size_only_ci.ssh.sha256` | [9.4, 5.0, 14.4] | [16.9, -1.0, 23.2] |
| changed | `rq3.throughput_drop_vs_size_only_ci.ssh.sha256+mac` | [6.9, 2.8, 13.4] | [16.1, -0.6, 21.2] |
| changed | `rq3.throughput_drop_vs_size_only_ci.ssh.sha256-nocomp` | [23.5, 21.5, 33.0] | [1.7, -14.8, 9.0] |
| changed | `rq3.throughput_drop_vs_size_only_pct.bgl.blake3` | 10.7 | 6.7 |
| changed | `rq3.throughput_drop_vs_size_only_pct.bgl.sha256` | 10.0 | 10.2 |
| changed | `rq3.throughput_drop_vs_size_only_pct.bgl.sha256+mac` | 11.1 | 8.7 |
| changed | `rq3.throughput_drop_vs_size_only_pct.bgl.sha256-nocomp` | 18.2 | 8.8 |
| changed | `rq3.throughput_drop_vs_size_only_pct.hdfs.blake3` | 9.2 | 8.6 |
| changed | `rq3.throughput_drop_vs_size_only_pct.hdfs.sha256` | 10.2 | 9.9 |
| changed | `rq3.throughput_drop_vs_size_only_pct.hdfs.sha256+mac` | 8.2 | 8.1 |
| changed | `rq3.throughput_drop_vs_size_only_pct.hdfs.sha256-nocomp` | 19.6 | 10.1 |
| changed | `rq3.throughput_drop_vs_size_only_pct.ssh.sha256` | 9.4 | 16.9 |
| changed | `rq3.throughput_drop_vs_size_only_pct.ssh.sha256+mac` | 6.9 | 16.1 |
| changed | `rq3.throughput_drop_vs_size_only_pct.ssh.sha256-nocomp` | 23.5 | 1.7 |
| changed | `rq3.throughput_mib_s.bgl|blake3` | [185.01999999999998, 176.54, 192.65] | [444.11, 432.95500000000004, 450.45] |
| changed | `rq3.throughput_mib_s.bgl|sha256` | [186.39499999999998, 182.10500000000002, 196.05] | [427.055, 415.575, 438.20500000000004] |
| changed | `rq3.throughput_mib_s.bgl|sha256+mac` | [184.14, 177.45, 193.39] | [434.335, 393.76, 448.58] |
| changed | `rq3.throughput_mib_s.bgl|sha256-batch1` | [36.72, 36.31, 37.22] | [48.17, 47.83, 48.84] |
| changed | `rq3.throughput_mib_s.bgl|sha256-batch16` | [229.1, 226.99, 245.17] | [389.47, 349.54, 452.38] |
| changed | `rq3.throughput_mib_s.bgl|sha256-batch4` | [111.04, 110.22, 115.09] | [182.75, 177.0, 185.8] |
| changed | `rq3.throughput_mib_s.bgl|sha256-batch64` | [310.57, 302.15, 324.35] | [476.23, 360.8, 497.68] |
| changed | `rq3.throughput_mib_s.bgl|sha256-nocomp` | [169.51, 162.475, 175.73] | [433.79499999999996, 396.85, 446.47] |
| changed | `rq3.throughput_mib_s.bgl|size-only` | [207.14, 191.625, 216.26] | [475.765, 452.37, 491.64] |
| changed | `rq3.throughput_mib_s.hdfs|blake3` | [188.45, 185.71, 190.54000000000002] | [442.745, 422.82, 444.43] |
| changed | `rq3.throughput_mib_s.hdfs|sha256` | [186.24, 180.695, 189.695] | [436.36, 422.615, 450.65999999999997] |
| changed | `rq3.throughput_mib_s.hdfs|sha256+mac` | [190.42000000000002, 185.79, 193.015] | [444.975, 414.96, 455.38] |
| changed | `rq3.throughput_mib_s.hdfs|sha256-batch1` | [36.51, 36.21, 36.84] | [48.61, 48.53, 49.5] |
| changed | `rq3.throughput_mib_s.hdfs|sha256-batch16` | [228.59, 226.14, 234.93] | [449.33, 418.17, 457.52] |
| changed | `rq3.throughput_mib_s.hdfs|sha256-batch4` | [108.96, 106.63, 111.77] | [185.93, 176.7, 189.91] |
| changed | `rq3.throughput_mib_s.hdfs|sha256-batch64` | [311.31, 307.65, 320.15] | [460.73, 415.31, 502.42] |
| changed | `rq3.throughput_mib_s.hdfs|sha256-nocomp` | [166.765, 160.66, 170.485] | [435.495, 413.35, 460.5] |
| changed | `rq3.throughput_mib_s.hdfs|size-only` | [207.45999999999998, 201.1, 210.04000000000002] | [484.29999999999995, 453.43, 499.135] |
| changed | `rq3.throughput_mib_s.ssh|blake3` | [182.97500000000002, 178.8, 187.79500000000002] | [268.83, 220.555, 275.195] |
| changed | `rq3.throughput_mib_s.ssh|sha256` | [180.09, 176.05, 186.70499999999998] | [242.68, 233.57125000000002, 269.32500000000005] |
| changed | `rq3.throughput_mib_s.ssh|sha256+mac` | [185.195, 176.29, 189.98] | [245.07999999999998, 239.16, 267.87] |
| changed | `rq3.throughput_mib_s.ssh|sha256-nocomp` | [152.135, 134.95499999999998, 153.63] | [287.225, 269.355, 294.98] |
| changed | `rq3.throughput_mib_s.ssh|size-only` | [198.82, 189.09, 208.315] | [292.16499999999996, 256.115, 305.765] |
| changed | `rq4.baseline_sources.vtop` | "rq4-baselines/results/20261122-v0104-rq4" | "rq4-baselines/results/20261123-v0111-rq4" |
| changed | `rq4.cells.corrupt|vtop.elapsed_s_median` | 9.115 | 8.295 |
| changed | `rq4.cells.kill|vtop.elapsed_s_median` | 36.06 | 25.92 |
| changed | `rq4.cells.lost|vtop.elapsed_s_median` | 9.935 | 7.779999999999999 |
| changed | `rq4.vtop_elapsed_s_max` | 40.5 | 26.68 |
| changed | `rq5_cost.t4g.large.cells.hdfs.blake3-readback.allowance_exceeded_median` | 112.5 | 8.0 |
| changed | `rq5_cost.t4g.large.cells.hdfs.blake3-readback.change_vs_size_only_pct` | [-18.9477, -21.1638, -17.6825] | [-4.9325, -8.4396, -3.2015] |
| changed | `rq5_cost.t4g.large.cells.hdfs.blake3-readback.cpu_s_per_gib` | [11.3872, 11.2604, 11.4735] | [10.2684, 10.1336, 10.4292] |
| changed | `rq5_cost.t4g.large.cells.hdfs.blake3-readback.cpu_steal_pct_max` | 1.109 | 2.213 |
| changed | `rq5_cost.t4g.large.cells.hdfs.blake3-readback.diff_vs_size_only_mib_s` | [-8.911, -10.112, -8.312] | [-8.843, -15.353, -5.7055] |
| changed | `rq5_cost.t4g.large.cells.hdfs.blake3-readback.per_batch_total_ms_median` | 320.9368 | 377.4 |
| changed | `rq5_cost.t4g.large.cells.hdfs.blake3-readback.throughput_mib_s` | [38.1185, 37.443, 38.695] | [170.436, 166.0605, 172.5495] |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.allowance_exceeded_median` | 28.0 | 0.0 |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.change_vs_size_only_pct` | [-3.8774, -6.3623, -1.9337] | [-2.5784, -5.585, 0.7814] |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.ci_resolution` | "below 0 (resolved slowdown)" | "includes 0 (no resolved difference)" |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.cpu_s_per_gib` | [10.6005, 10.566, 10.8623] | [9.7812, 9.6231, 10.0325] |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.cpu_steal_pct_max` | 1.211 | 2.023 |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.diff_vs_size_only_mib_s` | [-1.8235, -3.0395, -0.9785] | [-4.6225, -10.206, 1.4535] |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.per_batch_total_ms_median` | 254.9842 | 325.3 |
| changed | `rq5_cost.t4g.large.cells.hdfs.sha256-store.throughput_mib_s` | [45.206, 44.5205, 46.166] | [174.6565, 171.806, 179.938] |
| changed | `rq5_cost.t4g.large.cells.hdfs.size-only.allowance_exceeded_median` | 40.0 | 21.0 |
| changed | `rq5_cost.t4g.large.cells.hdfs.size-only.cpu_s_per_gib` | [10.5411, 10.3887, 10.7618] | [9.6219, 9.4975, 9.7684] |
| changed | `rq5_cost.t4g.large.cells.hdfs.size-only.cpu_steal_pct_max` | 1.106 | 1.603 |
| changed | `rq5_cost.t4g.large.cells.hdfs.size-only.per_batch_total_ms_median` | 238.7737 | 302.9474 |
| changed | `rq5_cost.t4g.large.cells.hdfs.size-only.throughput_mib_s` | [47.0295, 46.801, 48.0535] | [179.279, 176.872, 183.535] |
| changed | `rq5_cost.t4g.large.run_id` | "20261122T041424Z-i-03c2592cd984f1276" | "20261123T075039Z-i-06644037c778e9a0d" |
| changed | `rq5_cost.t4g.large.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_cost.t4g.medium.az` | "us-east-1a" | "us-east-1d" |
| changed | `rq5_cost.t4g.medium.cells.bgl.blake3-readback.allowance_exceeded_median` | 19.0 | 0.0 |
| changed | `rq5_cost.t4g.medium.cells.bgl.blake3-readback.change_vs_size_only_pct` | [-19.2519, -22.2008, -16.9691] | [-6.6815, -12.4713, -0.3824] |
| changed | `rq5_cost.t4g.medium.cells.bgl.blake3-readback.cpu_s_per_gib` | [10.6002, 10.5169, 10.8477] | [10.3699, 10.1476, 10.4474] |
| changed | `rq5_cost.t4g.medium.cells.bgl.blake3-readback.cpu_steal_pct_max` | 0.157 | 4.089 |
| changed | `rq5_cost.t4g.medium.cells.bgl.blake3-readback.diff_vs_size_only_mib_s` | [-9.5675, -11.1551, -8.269] | [-11.305, -22.5635, -0.626] |
| changed | `rq5_cost.t4g.medium.cells.bgl.blake3-readback.per_batch_total_ms_median` | 310.1333 | 382.8889 |
| changed | `rq5_cost.t4g.medium.cells.bgl.blake3-readback.throughput_mib_s` | [40.129, 38.375, 40.858] | [157.8925, 154.1605, 165.911] |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.allowance_exceeded_median` | 2.0 | 10.0 |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.change_vs_size_only_pct` | [-3.1964, -5.1712, -0.3451] | [0.4796, -6.4945, 6.2256] |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.ci_resolution` | "below 0 (resolved slowdown)" | "includes 0 (no resolved difference)" |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.cpu_s_per_gib` | [10.0102, 9.9229, 10.0818] | [9.707, 9.536, 9.9259] |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.cpu_steal_pct_max` | 0.182 | 2.798 |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.diff_vs_size_only_mib_s` | [-1.5885, -2.605, -0.2205] | [0.8115, -11.666, 10.424] |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.per_batch_total_ms_median` | 241.5667 | 326.8444 |
| changed | `rq5_cost.t4g.medium.cells.bgl.sha256-store.throughput_mib_s` | [48.108, 47.583, 48.8815] | [170.009, 164.554, 176.71] |
| changed | `rq5_cost.t4g.medium.cells.bgl.size-only.allowance_exceeded_median` | 54.0 | 0.0 |
| changed | `rq5_cost.t4g.medium.cells.bgl.size-only.cpu_s_per_gib` | [9.9142, 9.7208, 10.033] | [9.6342, 9.4555, 10.1422] |
| changed | `rq5_cost.t4g.medium.cells.bgl.size-only.cpu_steal_pct_max` | 0.117 | 20.781 |
| changed | `rq5_cost.t4g.medium.cells.bgl.size-only.per_batch_total_ms_median` | 230.1111 | 314.1444 |
| changed | `rq5_cost.t4g.medium.cells.bgl.size-only.throughput_mib_s` | [49.6965, 48.398, 50.471] | [169.1975, 161.81, 179.628] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.blake3-readback.allowance_exceeded_median` | 78.0 | 1.0 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.blake3-readback.change_vs_size_only_pct` | [-17.805, -19.5936, -16.767] | [-7.9767, -11.9114, -1.4032] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.blake3-readback.cpu_s_per_gib` | [10.9686, 10.8509, 11.1326] | [10.4568, 10.2777, 10.85] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.blake3-readback.cpu_steal_pct_max` | 0.11 | 1.923 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.blake3-readback.diff_vs_size_only_mib_s` | [-8.7255, -9.81, -8.1219] | [-13.8645, -20.918, -2.359] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.blake3-readback.per_batch_total_ms_median` | 305.7895 | 391.0737 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.blake3-readback.throughput_mib_s` | [40.2805, 40.0175, 40.4645] | [159.9475, 153.835, 168.916] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.allowance_exceeded_median` | 11.0 | 25.5 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.change_vs_size_only_pct` | [-3.3322, -5.5859, -1.9087] | [-3.2552, -7.4626, 1.8667] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.ci_resolution` | "below 0 (resolved slowdown)" | "includes 0 (no resolved difference)" |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.cpu_s_per_gib` | [10.1501, 10.0949, 10.2537] | [9.9498, 9.7384, 10.0665] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.cpu_steal_pct_max` | 0.09 | 1.582 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.diff_vs_size_only_mib_s` | [-1.633, -2.7575, -0.9255] | [-5.658, -13.1836, 3.147] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.per_batch_total_ms_median` | 247.4211 | 335.8684 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.sha256-store.throughput_mib_s` | [47.373, 46.803, 47.809] | [168.154, 161.587, 175.15] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.size-only.allowance_exceeded_median` | 46.5 | 26.0 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.size-only.cpu_s_per_gib` | [10.1568, 10.0806, 10.2654] | [9.7277, 9.6307, 9.962] |
| changed | `rq5_cost.t4g.medium.cells.hdfs.size-only.cpu_steal_pct_max` | 0.529 | 1.941 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.size-only.per_batch_total_ms_median` | 232.3789 | 314.2632 |
| changed | `rq5_cost.t4g.medium.cells.hdfs.size-only.throughput_mib_s` | [49.006, 48.422, 50.019] | [173.812, 167.9315, 176.853] |
| changed | `rq5_cost.t4g.medium.cells.ssh.blake3-readback.change_vs_size_only_pct` | [-16.2886, -19.9246, -13.7217] | [-7.3882, -19.6182, 10.0437] |
| changed | `rq5_cost.t4g.medium.cells.ssh.blake3-readback.ci_resolution` | "below 0 (resolved slowdown)" | "includes 0 (no resolved difference)" |
| changed | `rq5_cost.t4g.medium.cells.ssh.blake3-readback.cpu_s_per_gib` | [11.2994, 10.5572, 11.537] | [11.1524, 10.4994, 11.4822] |
| changed | `rq5_cost.t4g.medium.cells.ssh.blake3-readback.cpu_steal_pct_max` | 0.13 | 1.077 |
| changed | `rq5_cost.t4g.medium.cells.ssh.blake3-readback.diff_vs_size_only_mib_s` | [-7.51, -9.3007, -6.169] | [-7.1415, -20.926, 8.414] |
| changed | `rq5_cost.t4g.medium.cells.ssh.blake3-readback.per_batch_total_ms_median` | 291.8 | 316.1 |
| changed | `rq5_cost.t4g.medium.cells.ssh.blake3-readback.throughput_mib_s` | [38.596, 37.248, 39.6295] | [89.52, 83.095, 96.625] |
| changed | `rq5_cost.t4g.medium.cells.ssh.sha256-store.change_vs_size_only_pct` | [-3.4985, -6.5603, 0.0918] | [-0.7231, -11.6819, 20.5842] |
| changed | `rq5_cost.t4g.medium.cells.ssh.sha256-store.cpu_s_per_gib` | [10.8197, 10.2347, 10.9937] | [10.5308, 10.3502, 10.77] |
| changed | `rq5_cost.t4g.medium.cells.ssh.sha256-store.cpu_steal_pct_max` | 0.148 | 1.115 |
| changed | `rq5_cost.t4g.medium.cells.ssh.sha256-store.diff_vs_size_only_mib_s` | [-1.613, -3.07, 0.0436] | [-0.699, -12.4945, 17.3049] |
| changed | `rq5_cost.t4g.medium.cells.ssh.sha256-store.per_batch_total_ms_median` | 231.0 | 269.1 |
| changed | `rq5_cost.t4g.medium.cells.ssh.sha256-store.throughput_mib_s` | [44.493, 43.447, 45.783] | [95.9625, 90.947, 106.083] |
| changed | `rq5_cost.t4g.medium.cells.ssh.size-only.cpu_s_per_gib` | [10.6383, 10.4146, 10.7327] | [10.8211, 10.0307, 11.0727] |
| changed | `rq5_cost.t4g.medium.cells.ssh.size-only.cpu_steal_pct_max` | 0.148 | 1.261 |
| changed | `rq5_cost.t4g.medium.cells.ssh.size-only.per_batch_total_ms_median` | 225.7 | 255.9 |
| changed | `rq5_cost.t4g.medium.cells.ssh.size-only.throughput_mib_s` | [46.106, 44.822, 47.171] | [96.6615, 82.429, 106.666] |
| changed | `rq5_cost.t4g.medium.run_id` | "20261122T021852Z-i-0d197e09de6af68de" | "20261123T075141Z-i-08103b83185393821" |
| changed | `rq5_cost.t4g.medium.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_perf.claims.confluent_over_vtop_size_only.ap-southeast-2` | 2.98 | 0.68 |
| changed | `rq5_perf.claims.confluent_over_vtop_size_only.us-east-1` | 1.54 | 1.1 |
| changed | `rq5_perf.claims.confluent_over_vtop_store.ap-southeast-2` | 3.65 | 0.66 |
| changed | `rq5_perf.claims.confluent_over_vtop_store.us-east-1` | 1.64 | 1.08 |
| changed | `rq5_perf.claims.cpu_s_per_gib.ap-southeast-2.confluent` | 55.788 | 53.279 |
| changed | `rq5_perf.claims.cpu_s_per_gib.ap-southeast-2.fluentbit` | 26.221 | 26.086 |
| changed | `rq5_perf.claims.cpu_s_per_gib.ap-southeast-2.vector` | 207.333 | 201.028 |
| changed | `rq5_perf.claims.cpu_s_per_gib.ap-southeast-2.vtop-blake3-readback` | 24.46 | 23.483 |
| changed | `rq5_perf.claims.cpu_s_per_gib.ap-southeast-2.vtop-sha256-store` | 23.953 | 23.119 |
| changed | `rq5_perf.claims.cpu_s_per_gib.ap-southeast-2.vtop-size-only` | 23.869 | 22.755 |
| changed | `rq5_perf.claims.cpu_s_per_gib.us-east-1.confluent` | 53.101 | 53.211 |
| changed | `rq5_perf.claims.cpu_s_per_gib.us-east-1.fluentbit` | 26.295 | 26.395 |
| changed | `rq5_perf.claims.cpu_s_per_gib.us-east-1.vector` | 203.792 | 205.662 |
| changed | `rq5_perf.claims.cpu_s_per_gib.us-east-1.vtop-blake3-readback` | 25.279 | 23.9 |
| changed | `rq5_perf.claims.cpu_s_per_gib.us-east-1.vtop-sha256-gzip6` | 49.813 | 45.829 |
| changed | `rq5_perf.claims.cpu_s_per_gib.us-east-1.vtop-sha256-store` | 23.961 | 22.94 |
| changed | `rq5_perf.claims.cpu_s_per_gib.us-east-1.vtop-size-only` | 24.556 | 22.728 |
| changed | `rq5_perf.claims.faster_than_vtop_store_resolved.ap-southeast-2` | ["confluent", "vector"] | [] |
| changed | `rq5_perf.claims.fault_sinks_rq4_comparable` | 26 | 28 |
| changed | `rq5_perf.claims.fault_sinks_unsafe_rq4_comparable` | 26 | 28 |
| changed | `rq5_perf.claims.fault_vtop_damage_before_verification_ms` | [6.3, 18.1] | [] |
| changed | `rq5_perf.claims.fault_vtop_rq4_comparable` | 0 | 4 |
| changed | `rq5_perf.claims.fault_vtop_vs_verification.after_verification` | 8 | 10 |
| removed | `rq5_perf.claims.fault_vtop_vs_verification.before_verification` | 2 | "\u2014" |
| changed | `rq5_perf.claims.kill_duplicate_records.ap-southeast-2.vector` | [0, 0] | [120000, 240000] |
| changed | `rq5_perf.claims.kill_duplicate_records.ap-southeast-2.vtop-sha256-store` | [0, 0] | [118318, 0] |
| changed | `rq5_perf.claims.kill_duplicate_records.us-east-1.fluentbit` | [0, 0, 0] | [0, 0, 35730] |
| changed | `rq5_perf.claims.kill_duplicate_records.us-east-1.vector` | [168529, 0, 240000] | [132571, 360000, 240000] |
| changed | `rq5_perf.claims.kill_first_commit_s.ap-southeast-2.confluent` | 51.159 | 51.173 |
| changed | `rq5_perf.claims.kill_first_commit_s.ap-southeast-2.fluentbit` | 45.2955 | 45.392 |
| changed | `rq5_perf.claims.kill_first_commit_s.ap-southeast-2.vector` | 15.518 | 15.594 |
| changed | `rq5_perf.claims.kill_first_commit_s.ap-southeast-2.vtop-sha256-store` | 5.624 | 2.8625 |
| changed | `rq5_perf.claims.kill_first_commit_s.us-east-1.confluent` | 50.102 | 49.66 |
| changed | `rq5_perf.claims.kill_first_commit_s.us-east-1.fluentbit` | 45.282 | 45.274 |
| changed | `rq5_perf.claims.kill_first_commit_s.us-east-1.vector` | 10.735 | 10.499 |
| changed | `rq5_perf.claims.kill_first_commit_s.us-east-1.vtop-sha256-store` | 1.695 | 2.744 |
| changed | `rq5_perf.claims.live_p50_s.ap-southeast-2.confluent` | 4.1792 | 4.2005 |
| changed | `rq5_perf.claims.live_p50_s.ap-southeast-2.fluentbit` | 4.5238 | 4.4326 |
| changed | `rq5_perf.claims.live_p50_s.ap-southeast-2.vector` | 6.1308 | 6.3895 |
| changed | `rq5_perf.claims.live_p50_s.ap-southeast-2.vtop-blake3-readback` | 6.7391 | 5.4956 |
| changed | `rq5_perf.claims.live_p50_s.ap-southeast-2.vtop-sha256-store` | 4.6957 | 4.5797 |
| changed | `rq5_perf.claims.live_p50_s.ap-southeast-2.vtop-size-only` | 4.4506 | 4.3002 |
| changed | `rq5_perf.claims.live_p50_s.us-east-1.confluent` | 2.6761 | 2.4994 |
| changed | `rq5_perf.claims.live_p50_s.us-east-1.fluentbit` | 3.1782 | 3.1576 |
| changed | `rq5_perf.claims.live_p50_s.us-east-1.vector` | 5.1553 | 5.1663 |
| changed | `rq5_perf.claims.live_p50_s.us-east-1.vtop-blake3-readback` | 2.8127 | 2.823 |
| changed | `rq5_perf.claims.live_p50_s.us-east-1.vtop-sha256-store` | 2.698 | 2.8282 |
| changed | `rq5_perf.claims.live_p50_s.us-east-1.vtop-size-only` | 2.7326 | 2.8275 |
| changed | `rq5_perf.claims.peak_anon_mib.ap-southeast-2.confluent` | 1129.6953 | 1122.3086 |
| changed | `rq5_perf.claims.peak_anon_mib.ap-southeast-2.fluentbit` | 144.0547 | 141.7188 |
| changed | `rq5_perf.claims.peak_anon_mib.ap-southeast-2.vector` | 572.7656 | 562.5391 |
| changed | `rq5_perf.claims.peak_anon_mib.ap-southeast-2.vtop-blake3-readback` | 218.9023 | 352.25 |
| changed | `rq5_perf.claims.peak_anon_mib.ap-southeast-2.vtop-sha256-store` | 228.1055 | 317.957 |
| changed | `rq5_perf.claims.peak_anon_mib.ap-southeast-2.vtop-size-only` | 235.332 | 352.7109 |
| changed | `rq5_perf.claims.peak_anon_mib.us-east-1.confluent` | 1012.7266 | 1171.5586 |
| changed | `rq5_perf.claims.peak_anon_mib.us-east-1.fluentbit` | 131.9609 | 123.7109 |
| changed | `rq5_perf.claims.peak_anon_mib.us-east-1.vector` | 559.7969 | 556.9336 |
| changed | `rq5_perf.claims.peak_anon_mib.us-east-1.vtop-blake3-readback` | 224.3555 | 222.582 |
| changed | `rq5_perf.claims.peak_anon_mib.us-east-1.vtop-sha256-gzip6` | 206.6719 | 240.0078 |
| changed | `rq5_perf.claims.peak_anon_mib.us-east-1.vtop-sha256-store` | 220.2734 | 209.5625 |
| changed | `rq5_perf.claims.peak_anon_mib.us-east-1.vtop-size-only` | 227.7422 | 223.3008 |
| changed | `rq5_perf.claims.rtt_ms.ap-southeast-2` | 196.43 | 203.76 |
| changed | `rq5_perf.claims.rtt_ms.us-east-1` | 0.45 | 0.49 |
| changed | `rq5_perf.claims.size_only_vs_store_pct.ap-southeast-2` | [22.7362, 8.8744, 39.0835] | [-3.2028, -15.8073, 5.9611] |
| changed | `rq5_perf.claims.size_only_vs_store_pct.us-east-1` | [6.3537, -2.2371, 23.1506] | [-1.6416, -11.4223, 9.7406] |
| changed | `rq5_perf.claims.slower_than_vtop_store_resolved.ap-southeast-2` | ["fluentbit"] | ["confluent", "vector", "fluentbit"] |
| changed | `rq5_perf.claims.vector_over_vtop_store.ap-southeast-2` | 1.32 | 0.27 |
| changed | `rq5_perf.claims.vector_over_vtop_store.us-east-1` | 0.41 | 0.27 |
| changed | `rq5_perf.claims.vtop_store_cores.ap-southeast-2` | 0.158 | 0.785 |
| changed | `rq5_perf.claims.vtop_store_cores.us-east-1` | 0.54 | 0.783 |
| changed | `rq5_perf.distance_effect.confluent.done_far_vs_near_pct` | [-31.5088, -34.4733, -28.6957] | [-38.0882, -40.2025, -32.9363] |
| changed | `rq5_perf.distance_effect.confluent.live_p50_far_minus_near_s` | [1.5031, 1.4803, 1.5377] | [1.7011, 1.1575, 1.7435] |
| changed | `rq5_perf.distance_effect.fluentbit.done_far_vs_near_pct` | [0.0621, -0.3502, 0.0827] | [-0.0621, -0.1448, 0.3724] |
| changed | `rq5_perf.distance_effect.fluentbit.live_p50_far_minus_near_s` | [1.3456, 1.3213, 1.6469] | [1.275, 1.0796, 1.7111] |
| changed | `rq5_perf.distance_effect.vector.done_far_vs_near_pct` | [-1.3811, -6.7305, 2.7573] | [1.3283, -2.7126, 4.3288] |
| changed | `rq5_perf.distance_effect.vector.live_p50_far_minus_near_s` | [0.9755, 0.9061, 1.0243] | [1.2233, 0.9776, 1.453] |
| changed | `rq5_perf.distance_effect.vtop-blake3-readback.done_far_vs_near_pct` | [-76.8189, -79.9414, -73.3223] | [-7.5004, -14.7674, 5.7177] |
| changed | `rq5_perf.distance_effect.vtop-blake3-readback.live_p50_far_minus_near_s` | [3.9264, 3.8374, 3.9795] | [2.6726, 2.4472, 2.9134] |
| changed | `rq5_perf.distance_effect.vtop-sha256-store.done_far_vs_near_pct` | [-69.2927, -71.7666, -66.0555] | [1.2641, -8.2373, 18.5107] |
| changed | `rq5_perf.distance_effect.vtop-sha256-store.live_p50_far_minus_near_s` | [1.9977, 1.8351, 2.0548] | [1.7515, 1.6902, 1.8925] |
| changed | `rq5_perf.distance_effect.vtop-size-only.done_far_vs_near_pct` | [-64.5626, -68.51, -61.552] | [-0.3431, -7.3101, 8.4829] |
| changed | `rq5_perf.distance_effect.vtop-size-only.live_p50_far_minus_near_s` | [1.718, 1.6614, 1.7392] | [1.4727, 1.4496, 1.5531] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.confluent.first_commit_after_s` | [51.159, 50.378, 51.94] | [51.173, 51.0, 51.346] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.confluent.first_object_after_s` | [51.4625, 50.792, 52.133] | [1.5085, 0.436, 2.581] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.confluent.ready_s` | [43.909, 43.686, 44.132] | [43.9535, 43.639, 44.268] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.confluent.resteady_s` | [62.6705, 61.705, 63.636] | [75.971, 74.154, 77.788] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.fluentbit.first_commit_after_s` | [45.2955, 45.294, 45.297] | [45.392, 45.267, 45.517] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.fluentbit.first_object_after_s` | [3.7535, 3.572, 3.935] | [2.7345, 2.44, 3.029] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.fluentbit.ready_s` | [0.268, 0.258, 0.278] | [0.2815, 0.268, 0.295] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.fluentbit.resteady_s` | [53.7995, 53.798, 53.801] | [53.8995, 53.777, 54.022] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vector.duplicate_records` | [0, 0] | [120000, 240000] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vector.first_commit_after_s` | [15.518, 15.5, 15.536] | [15.594, 15.503, 15.685] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vector.first_object_after_s` | [14.4525, 14.242, 14.663] | [6.293, 0.46, 12.126] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vector.ready_s` | [0.314, 0.307, 0.321] | [0.322, 0.313, 0.331] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vector.resteady_s` | [28.0245, 25.506, 30.543] | [25.606, 25.514, 25.698] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vtop-sha256-store.duplicate_records` | [0, 0] | [118318, 0] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vtop-sha256-store.first_commit_after_s` | [5.624, 4.996, 6.252] | [2.8625, 1.228, 4.497] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vtop-sha256-store.first_object_after_s` | [6.6855, 5.653, 7.718] | [0.131, 0.065, 0.197] |
| changed | `rq5_perf.legs.ap-southeast-2.kill.vtop-sha256-store.resteady_s` | [11.7595, 11.254, 12.265] | [13.1485, 12.519, 13.778] |
| changed | `rq5_perf.legs.ap-southeast-2.live.confluent.commit_s_p50` | [4.0655, 4.0252, 4.1058] | [4.0404, 4.0073, 4.0735] |
| changed | `rq5_perf.legs.ap-southeast-2.live.confluent.end_to_end_s_p100` | [6.4259, 6.3554, 6.4964] | [6.4368, 6.4311, 6.4426] |
| changed | `rq5_perf.legs.ap-southeast-2.live.confluent.end_to_end_s_p50` | [4.1792, 4.1629, 4.1955] | [4.2005, 4.1625, 4.2385] |
| changed | `rq5_perf.legs.ap-southeast-2.live.confluent.end_to_end_s_p90` | [5.8199, 5.8161, 5.8237] | [5.858, 5.834, 5.882] |
| changed | `rq5_perf.legs.ap-southeast-2.live.confluent.end_to_end_s_p99` | [6.2504, 6.223, 6.2777] | [6.3087, 6.3025, 6.3148] |
| changed | `rq5_perf.legs.ap-southeast-2.live.confluent.object_visible_s_p50` | [4.1188, 4.0887, 4.1488] | [4.1969, 4.1582, 4.2357] |
| changed | `rq5_perf.legs.ap-southeast-2.live.fluentbit.commit_s_p50` | [0.4265, 0.3727, 0.4804] | [0.391, 0.347, 0.435] |
| changed | `rq5_perf.legs.ap-southeast-2.live.fluentbit.end_to_end_s_p100` | [7.513, 7.4909, 7.5351] | [7.2415, 6.892, 7.591] |
| changed | `rq5_perf.legs.ap-southeast-2.live.fluentbit.end_to_end_s_p50` | [4.5238, 4.5084, 4.5392] | [4.4326, 4.3343, 4.5309] |
| changed | `rq5_perf.legs.ap-southeast-2.live.fluentbit.end_to_end_s_p90` | [6.3069, 6.2861, 6.3276] | [6.0566, 5.992, 6.1213] |
| changed | `rq5_perf.legs.ap-southeast-2.live.fluentbit.end_to_end_s_p99` | [7.1132, 7.091, 7.1354] | [6.9749, 6.7574, 7.1924] |
| changed | `rq5_perf.legs.ap-southeast-2.live.fluentbit.object_visible_s_p50` | [4.5238, 4.5084, 4.5392] | [4.4326, 4.3343, 4.5309] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vector.commit_s_p50` | [6.1308, 6.1, 6.1617] | [6.3895, 6.1689, 6.6102] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vector.end_to_end_s_p100` | [10.1389, 10.1127, 10.1651] | [10.5549, 10.1766, 10.9331] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vector.end_to_end_s_p50` | [6.1308, 6.1, 6.1617] | [6.3895, 6.1689, 6.6102] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vector.end_to_end_s_p90` | [8.6341, 8.6037, 8.6645] | [8.8013, 8.6731, 8.9295] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vector.end_to_end_s_p99` | [9.9302, 9.9009, 9.9594] | [10.2495, 9.9657, 10.5333] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vector.object_visible_s_p50` | [3.8493, 3.811, 3.8875] | [3.9504, 3.9142, 3.9865] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-blake3-readback.commit_s_p50` | [6.7391, 6.737, 6.7412] | [5.4956, 5.2969, 5.6944] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-blake3-readback.end_to_end_s_p100` | [10.0063, 9.6071, 10.4055] | [8.7279, 8.0748, 9.381] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-blake3-readback.end_to_end_s_p50` | [6.7391, 6.737, 6.7412] | [5.4956, 5.2969, 5.6944] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-blake3-readback.end_to_end_s_p90` | [8.1196, 7.8886, 8.3506] | [7.1101, 7.0003, 7.2199] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-blake3-readback.end_to_end_s_p99` | [9.6072, 9.207, 10.0073] | [8.4184, 7.8556, 8.9813] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-blake3-readback.object_visible_s_p50` | [5.7598, 5.7197, 5.7999] | [4.1707, 4.1497, 4.1918] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-sha256-store.commit_s_p50` | [4.6957, 4.6409, 4.7505] | [4.5545, 4.5317, 4.5774] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-sha256-store.end_to_end_s_p100` | [7.001, 6.9929, 7.0092] | [6.9135, 6.8869, 6.9402] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-sha256-store.end_to_end_s_p50` | [4.6957, 4.6409, 4.7505] | [4.5797, 4.5317, 4.6278] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-sha256-store.end_to_end_s_p90` | [6.1312, 6.1086, 6.1539] | [6.1395, 6.0961, 6.1828] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-sha256-store.end_to_end_s_p99` | [6.7561, 6.7452, 6.767] | [6.7546, 6.7101, 6.7992] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-sha256-store.object_visible_s_p50` | [4.1972, 4.1883, 4.206] | [4.1317, 4.1282, 4.1352] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-size-only.commit_s_p50` | [4.4489, 4.4332, 4.4647] | [4.2966, 4.2905, 4.3027] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-size-only.end_to_end_s_p100` | [7.0202, 7.0028, 7.0376] | [6.6982, 6.5398, 6.8567] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-size-only.end_to_end_s_p50` | [4.4506, 4.4332, 4.4681] | [4.3002, 4.2905, 4.3098] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-size-only.end_to_end_s_p90` | [5.971, 5.9556, 5.9865] | [5.8677, 5.8158, 5.9195] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-size-only.end_to_end_s_p99` | [6.646, 6.6045, 6.6875] | [6.4258, 6.2384, 6.6131] |
| changed | `rq5_perf.legs.ap-southeast-2.live.vtop-size-only.object_visible_s_p50` | [3.9398, 3.8551, 4.0245] | [3.8409, 3.8128, 3.8689] |
| changed | `rq5_perf.legs.ap-southeast-2.rtt_sink_ms_median.end` | 196.25 | 202.95 |
| changed | `rq5_perf.legs.ap-southeast-2.rtt_sink_ms_median.start` | 196.43 | 203.76 |
| changed | `rq5_perf.legs.ap-southeast-2.session` | "20261122T032729Z-apse2" | "20261123T074943Z-apse2" |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.archived_mib_s` | [26.646, 25.33, 26.69] | [23.706, 23.399, 25.392] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.committed_mib_s` | [25.956, 25.391, 26.375] | [23.598, 22.619, 25.156] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.cpu_cores_median` | 1.434 | 1.321 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.cpu_per_gib_vs_ref_pct` | [132.9061, 118.3838, 164.5097] | [130.4555, 115.4627, 180.3663] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.cpu_s_per_gib` | [55.788, 52.672, 60.131] | [53.279, 51.78, 63.688] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.done_mib_s` | [25.902, 25.33, 26.326] | [23.472, 22.973, 25.395] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.done_vs_ref_pct` | [265.3315, 237.0144, 289.15] | [-33.708, -42.4683, -22.4083] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.ena_allowance_exceeded_sink` | 3 | 0 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.peak_anon_mib_median` | 1129.6953 | 1122.3086 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.sink_ec2_usd_per_gib` | 0.000931 | 0.001028 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.confluent.transfer_usd_per_gib` | 0.014174 | 0.014182 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.archived_mib_s` | [4.837, 4.829, 4.838] | [4.831, 4.827, 4.852] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.committed_mib_s` | [4.837, 4.832, 4.837] | [4.837, 4.836, 4.837] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.compression_ratio_median` | 8.5462 | 8.5507 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.cpu_per_gib_vs_ref_pct` | [9.4685, 8.4539, 15.7172] | [12.8336, 8.0809, 15.8743] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.cpu_s_per_gib` | [26.221, 26.158, 26.306] | [26.086, 25.974, 26.322] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.done_mib_s` | [4.837, 4.829, 4.838] | [4.831, 4.827, 4.852] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.done_vs_ref_pct` | [-31.7772, -35.7504, -28.4848] | [-86.3558, -87.9116, -85.1752] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.ena_allowance_exceeded_sink` | 221 | 173 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.peak_anon_mib_median` | 144.0547 | 141.7188 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.raw_mib_per_object_median` | 17.0914 | 17.0907 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.sink_ec2_usd_per_gib` | 0.004987 | 0.004993 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.fluentbit.transfer_usd_per_gib` | 0.01259 | 0.012581 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.archived_mib_s` | [9.333, 9.142, 9.634] | [9.717, 9.594, 9.772] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.committed_mib_s` | [9.354, 9.217, 9.615] | [9.746, 9.606, 9.761] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.compression_ratio_median` | 7.7648 | 7.8548 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.cpu_cores_median` | 1.894 | 1.892 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.cpu_per_gib_vs_ref_pct` | [765.5826, 739.2263, 825.7467] | [769.5359, 725.8073, 793.5596] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.cpu_s_per_gib` | [207.333, 202.413, 210.45] | [201.028, 198.458, 202.981] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.done_mib_s` | [9.354, 9.217, 9.615] | [9.612, 9.606, 9.761] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.done_vs_ref_pct` | [31.9323, 22.6317, 42.1286] | [-72.8528, -75.9435, -70.1763] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.ena_allowance_exceeded_sink` | 24 | 4 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.peak_anon_mib_median` | 572.7656 | 562.5391 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.raw_mib_per_object_median` | 16.2598 | 16.3164 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.sink_ec2_usd_per_gib` | 0.002579 | 0.002509 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vector.transfer_usd_per_gib` | 0.013762 | 0.0136 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.archived_mib_s` | [5.268, 5.076, 5.588] | [31.311, 30.924, 35.985] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.committed_mib_s` | [5.273, 5.074, 5.629] | [31.115, 30.439, 35.537] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.compression_ratio_median` | 7.9278 | 7.9285 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.cpu_cores_median` | 0.126 | 0.747 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.cpu_per_gib_vs_ref_pct` | [2.1166, -0.3151, 7.9708] | [1.5745, -2.9835, 10.6137] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.cpu_s_per_gib` | [24.46, 24.043, 24.545] | [23.483, 23.315, 25.127] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.data_objects_per_gib` | 79.0963 | 74.9334 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.done_mib_s` | [5.273, 5.074, 5.629] | [31.115, 30.439, 35.537] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.done_vs_ref_pct` | [-25.6276, -32.4907, -16.7923] | [-12.1219, -23.771, 8.5795] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.done_vs_size_only_pct` | [-39.4047, -46.0729, -31.211] | [-9.2143, -12.229, 5.7051] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.ena_allowance_exceeded_sink` | 671 | 265 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.peak_anon_mib_median` | 218.9023 | 352.25 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.raw_mib_per_object_median` | 13.6535 | 15.803 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.request_usd_per_gib_est` | 0.000949 | 0.000899 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.sink_ec2_usd_per_gib` | 0.004574 | 0.000775 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-blake3-readback.transfer_usd_per_gib` | 0.016532 | 0.016422 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.archived_mib_s` | [7.088, 6.77, 7.511] | [35.4, 32.729, 40.072] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.committed_mib_s` | [7.09, 6.765, 7.516] | [34.923, 32.74, 40.094] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.compression_ratio_median` | 7.9289 | 7.9291 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.cpu_cores_median` | 0.158 | 0.785 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.cpu_s_per_gib` | [23.953, 22.733, 24.119] | [23.119, 22.716, 24.032] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.data_objects_per_gib` | 77.0148 | 75.6272 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.done_mib_s` | [7.09, 6.765, 7.516] | [35.407, 32.729, 39.931] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.done_vs_size_only_pct` | [-18.5245, -28.1008, -8.151] | [3.3087, -5.6257, 18.7751] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.ena_allowance_exceeded_sink` | 918 | 87 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.peak_anon_mib_median` | 228.1055 | 317.957 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.raw_mib_per_object_median` | 13.8085 | 16.1127 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.request_usd_per_gib_est` | 0.000863 | 0.000847 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.sink_ec2_usd_per_gib` | 0.003402 | 0.000681 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-sha256-store.transfer_usd_per_gib` | 0.013793 | 0.013575 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.archived_mib_s` | [8.823, 8.179, 9.313] | [36.158, 34.429, 36.868] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.committed_mib_s` | [8.702, 8.178, 9.409] | [34.024, 33.466, 36.323] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.compression_ratio_median` | 7.9278 | 7.9281 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.cpu_cores_median` | 0.212 | 0.747 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.cpu_per_gib_vs_ref_pct` | [-0.3507, -4.8427, 9.528] | [-1.5745, -7.8728, 2.5357] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.cpu_s_per_gib` | [23.869, 22.951, 24.899] | [22.755, 22.14, 23.292] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.data_objects_per_gib` | 77.0148 | 78.4025 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.done_mib_s` | [8.702, 8.183, 9.409] | [34.273, 33.619, 34.68] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.done_vs_ref_pct` | [22.7362, 8.8744, 39.0835] | [-3.2028, -15.8073, 5.9611] |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.ena_allowance_exceeded_sink` | 1278 | 86 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.peak_anon_mib_median` | 235.332 | 352.7109 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.raw_mib_per_object_median` | 13.7219 | 15.0052 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.request_usd_per_gib_est` | 0.000832 | 0.000847 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.sink_ec2_usd_per_gib` | 0.002772 | 0.000704 |
| changed | `rq5_perf.legs.ap-southeast-2.tput.vtop-size-only.transfer_usd_per_gib` | 0.013751 | 0.013709 |
| changed | `rq5_perf.legs.ap-southeast-2.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/confluent.classes.ambiguous_within_one_poll` | 2 | 1 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/confluent.classes.damage_before_commit` | 3 | 4 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/confluent.rq4_comparable_trials` | 3 | 4 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/confluent.unsafe_trials_rq4_comparable` | 3 | 4 |
| added | `rq5_perf.legs.us-east-1.faults.corrupt/vector.classes.ambiguous_within_one_poll` | "\u2014" | 1 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vector.classes.damage_before_commit` | 5 | 4 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vector.rq4_comparable_trials` | 5 | 4 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vector.unsafe_trials_rq4_comparable` | 5 | 4 |
| removed | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.classes.damage_after_commit` | 1 | "\u2014" |
| added | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.classes.damage_before_commit` | "\u2014" | 1 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.damage_before_verification_ms` | [6.3] | [] |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.lost_committed_records` | [38176, 39058, 39003, 39498, 39058] | [38176, 39058, 38693, 39498, 39058] |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.rq4_comparable_trials` | 0 | 1 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.unsafe_trials_rq4_comparable` | 0 | 1 |
| changed | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.vtop_vs_verification.after_verification` | 4 | 5 |
| removed | `rq5_perf.legs.us-east-1.faults.corrupt/vtop-blake3-readback.vtop_vs_verification.before_verification` | 1 | "\u2014" |
| removed | `rq5_perf.legs.us-east-1.faults.lost/confluent.classes.ambiguous_within_one_poll` | 2 | "\u2014" |
| changed | `rq5_perf.legs.us-east-1.faults.lost/confluent.classes.damage_before_commit` | 3 | 5 |
| changed | `rq5_perf.legs.us-east-1.faults.lost/confluent.rq4_comparable_trials` | 3 | 5 |
| changed | `rq5_perf.legs.us-east-1.faults.lost/confluent.unsafe_trials_rq4_comparable` | 3 | 5 |
| changed | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.classes.ambiguous_within_one_poll` | 4 | 2 |
| removed | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.classes.damage_after_commit` | 1 | "\u2014" |
| added | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.classes.damage_before_commit` | "\u2014" | 3 |
| changed | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.damage_before_verification_ms` | [18.1] | [] |
| changed | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.rq4_comparable_trials` | 0 | 3 |
| changed | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.unsafe_trials_rq4_comparable` | 0 | 3 |
| changed | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.vtop_vs_verification.after_verification` | 4 | 5 |
| removed | `rq5_perf.legs.us-east-1.faults.lost/vtop-blake3-readback.vtop_vs_verification.before_verification` | 1 | "\u2014" |
| changed | `rq5_perf.legs.us-east-1.kill.confluent.first_commit_after_s` | [50.102, 49.884, 50.863] | [49.66, 48.886, 50.886] |
| changed | `rq5_perf.legs.us-east-1.kill.confluent.first_object_after_s` | [50.821, 49.849, 51.085] | [0.862, 0.338, 51.111] |
| changed | `rq5_perf.legs.us-east-1.kill.confluent.ready_s` | [45.252, 45.245, 45.773] | [44.724, 44.639, 45.644] |
| changed | `rq5_perf.legs.us-east-1.kill.confluent.resteady_s` | [58.356, 58.139, 59.12] | [58.664, 57.14, 58.891] |
| changed | `rq5_perf.legs.us-east-1.kill.fluentbit.duplicate_records` | [0, 0, 0] | [0, 0, 35730] |
| changed | `rq5_perf.legs.us-east-1.kill.fluentbit.first_commit_after_s` | [45.282, 45.273, 45.513] | [45.274, 45.255, 45.309] |
| changed | `rq5_perf.legs.us-east-1.kill.fluentbit.first_object_after_s` | [0.976, 0.708, 1.194] | [0.971, 0.954, 0.979] |
| changed | `rq5_perf.legs.us-east-1.kill.fluentbit.ready_s` | [0.298, 0.27, 0.322] | [0.25, 0.23, 0.271] |
| changed | `rq5_perf.legs.us-east-1.kill.fluentbit.resteady_s` | [53.787, 53.541, 54.025] | [53.778, 53.759, 53.825] |
| changed | `rq5_perf.legs.us-east-1.kill.vector.duplicate_records` | [168529, 0, 240000] | [132571, 360000, 240000] |
| changed | `rq5_perf.legs.us-east-1.kill.vector.first_commit_after_s` | [10.735, 10.48, 15.472] | [10.499, 10.498, 10.545] |
| changed | `rq5_perf.legs.us-east-1.kill.vector.first_object_after_s` | [9.712, 0.452, 9.726] | [10.738, 9.737, 10.793] |
| changed | `rq5_perf.legs.us-east-1.kill.vector.ready_s` | [0.325, 0.307, 0.354] | [0.319, 0.296, 0.348] |
| changed | `rq5_perf.legs.us-east-1.kill.vector.resteady_s` | [25.478, 20.487, 25.743] | [25.51, 25.509, 25.552] |
| changed | `rq5_perf.legs.us-east-1.kill.vtop-sha256-store.first_commit_after_s` | [1.695, 1.493, 1.993] | [2.744, 2.494, 2.992] |
| changed | `rq5_perf.legs.us-east-1.kill.vtop-sha256-store.first_object_after_s` | [0.731, 0.206, 1.719] | [2.731, 0.232, 2.981] |
| changed | `rq5_perf.legs.us-east-1.kill.vtop-sha256-store.resteady_s` | [13.502, 10.757, 21.992] | [12.016, 11.254, 17.519] |
| changed | `rq5_perf.legs.us-east-1.live.confluent.commit_s_p50` | [2.6761, 2.6578, 2.6819] | [2.4994, 2.4705, 3.005] |
| changed | `rq5_perf.legs.us-east-1.live.confluent.end_to_end_s_p100` | [4.6866, 4.6772, 4.6972] | [4.7098, 4.5091, 5.0188] |
| changed | `rq5_perf.legs.us-east-1.live.confluent.end_to_end_s_p50` | [2.6761, 2.6578, 2.6826] | [2.4994, 2.495, 3.005] |
| changed | `rq5_perf.legs.us-east-1.live.confluent.end_to_end_s_p90` | [4.2784, 4.2614, 4.2849] | [4.1013, 4.0973, 4.6079] |
| changed | `rq5_perf.legs.us-east-1.live.confluent.end_to_end_s_p99` | [4.6381, 4.6209, 4.6446] | [4.4608, 4.4567, 4.9678] |
| changed | `rq5_perf.legs.us-east-1.live.confluent.object_visible_s_p50` | [2.4366, 2.4243, 2.5663] | [2.2462, 2.2413, 2.265] |
| changed | `rq5_perf.legs.us-east-1.live.fluentbit.commit_s_p50` | [0.3174, 0.292, 0.4834] | [0.3923, 0.2965, 0.4014] |
| changed | `rq5_perf.legs.us-east-1.live.fluentbit.end_to_end_s_p100` | [5.5344, 5.2422, 5.826] | [5.8063, 5.1599, 5.9014] |
| changed | `rq5_perf.legs.us-east-1.live.fluentbit.end_to_end_s_p50` | [3.1782, 2.8923, 3.1871] | [3.1576, 2.8198, 3.2547] |
| changed | `rq5_perf.legs.us-east-1.live.fluentbit.end_to_end_s_p90` | [4.7878, 4.4926, 4.8681] | [4.8314, 4.4195, 4.9435] |
| changed | `rq5_perf.legs.us-east-1.live.fluentbit.end_to_end_s_p99` | [5.4008, 5.106, 5.4268] | [5.4065, 5.0239, 5.5022] |
| changed | `rq5_perf.legs.us-east-1.live.fluentbit.object_visible_s_p50` | [3.1782, 2.8923, 3.1871] | [3.1576, 2.8198, 3.2547] |
| changed | `rq5_perf.legs.us-east-1.live.vector.commit_s_p50` | [5.1553, 5.1374, 5.1939] | [5.1663, 5.1572, 5.1913] |
| changed | `rq5_perf.legs.us-east-1.live.vector.end_to_end_s_p100` | [9.1729, 9.152, 9.2036] | [9.1755, 9.1646, 9.2025] |
| changed | `rq5_perf.legs.us-east-1.live.vector.end_to_end_s_p50` | [5.1553, 5.1374, 5.1939] | [5.1663, 5.1572, 5.1913] |
| changed | `rq5_perf.legs.us-east-1.live.vector.end_to_end_s_p90` | [7.6611, 7.6403, 7.6973] | [7.6692, 7.6595, 7.6942] |
| changed | `rq5_perf.legs.us-east-1.live.vector.end_to_end_s_p99` | [8.9623, 8.9428, 8.9979] | [8.9704, 8.9616, 8.9968] |
| changed | `rq5_perf.legs.us-east-1.live.vector.object_visible_s_p50` | [2.6658, 2.6466, 2.6824] | [2.6778, 2.671, 2.6887] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-blake3-readback.commit_s_p50` | [2.7526, 2.7369, 2.7981] | [2.796, 2.77, 2.8277] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-blake3-readback.end_to_end_s_p100` | [4.9741, 4.913, 5.0117] | [4.9572, 4.8707, 5.0399] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-blake3-readback.end_to_end_s_p50` | [2.8127, 2.7617, 2.8996] | [2.823, 2.781, 2.8497] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-blake3-readback.end_to_end_s_p90` | [4.3341, 4.3002, 4.4521] | [4.3208, 4.2974, 4.3467] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-blake3-readback.end_to_end_s_p99` | [4.7861, 4.7308, 4.8551] | [4.7896, 4.7539, 4.811] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-blake3-readback.object_visible_s_p50` | [2.7483, 2.6384, 2.8143] | [2.6878, 2.6731, 2.6966] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-sha256-store.commit_s_p50` | [2.5925, 2.5807, 2.6807] | [2.8244, 2.7302, 2.8396] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-sha256-store.end_to_end_s_p100` | [4.8901, 4.881, 4.9722] | [4.9466, 4.9292, 5.1179] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-sha256-store.end_to_end_s_p50` | [2.698, 2.6957, 2.8058] | [2.8282, 2.7353, 2.8415] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-sha256-store.end_to_end_s_p90` | [4.2317, 4.2278, 4.3258] | [4.35, 4.248, 4.3869] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-sha256-store.end_to_end_s_p99` | [4.6835, 4.6516, 4.7815] | [4.7729, 4.6887, 4.8823] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-sha256-store.object_visible_s_p50` | [2.675, 2.6523, 2.7632] | [2.6357, 2.5844, 2.6516] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-size-only.commit_s_p50` | [2.6465, 2.6345, 2.6612] | [2.8123, 2.7502, 2.8368] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-size-only.end_to_end_s_p100` | [4.8951, 4.768, 4.9267] | [5.0014, 4.9702, 5.0059] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-size-only.end_to_end_s_p50` | [2.7326, 2.7289, 2.7718] | [2.8275, 2.7567, 2.8409] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-size-only.end_to_end_s_p90` | [4.2444, 4.2288, 4.2621] | [4.376, 4.2794, 4.387] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-size-only.end_to_end_s_p99` | [4.6853, 4.6454, 4.6983] | [4.8303, 4.6657, 4.8325] |
| changed | `rq5_perf.legs.us-east-1.live.vtop-size-only.object_visible_s_p50` | [2.7071, 2.6675, 2.7192] | [2.645, 2.605, 2.784] |
| removed | `rq5_perf.legs.us-east-1.rejudged.[0].file` | "rejudge-106-tput-vector-r4.json" | "\u2014" |
| removed | `rq5_perf.legs.us-east-1.rejudged.[0].pass` | true | "\u2014" |
| removed | `rq5_perf.legs.us-east-1.rejudged.[0].run` | "106-tput-vector-r4" | "\u2014" |
| changed | `rq5_perf.legs.us-east-1.rtt_sink_ms_median.end` | 0.63 | 0.83 |
| changed | `rq5_perf.legs.us-east-1.rtt_sink_ms_median.start` | 0.45 | 0.49 |
| changed | `rq5_perf.legs.us-east-1.session` | "20261122T041404Z-use1" | "20261123T075048Z-use1" |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.archived_mib_s` | [37.723, 36.534, 39.022] | [38.979, 37.714, 38.986] |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.committed_mib_s` | [37.593, 36.601, 39.088] | [37.789, 36.875, 38.215] |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.cpu_cores_median` | 1.96 | 1.97 |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.cpu_per_gib_vs_ref_pct` | [121.6143, 110.3411, 131.1978] | [131.9573, 127.5327, 140.061] |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.cpu_s_per_gib` | [53.101, 51.929, 54.992] | [53.211, 52.196, 55.07] |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.done_mib_s` | [37.818, 36.326, 38.774] | [37.912, 36.874, 38.534] |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.done_vs_ref_pct` | [63.7923, 51.0786, 79.2237] | [8.4284, 2.7871, 17.805] |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.ena_allowance_exceeded_sink` | 994 | 0 |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.peak_anon_mib_median` | 1012.7266 | 1171.5586 |
| changed | `rq5_perf.legs.us-east-1.tput.confluent.sink_ec2_usd_per_gib` | 0.000505 | 0.000504 |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.archived_mib_s` | [4.834, 4.834, 4.854] | [4.834, 4.834, 4.834] |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.committed_mib_s` | [4.836, 4.832, 4.836] | [4.836, 4.83, 4.837] |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.compression_ratio_median` | 8.5515 | 8.5533 |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.cpu_cores_median` | 0.124 | 0.125 |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.cpu_per_gib_vs_ref_pct` | [9.7408, 5.4385, 14.3692] | [15.061, 13.5079, 16.5257] |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.cpu_s_per_gib` | [26.295, 25.971, 26.425] | [26.395, 26.084, 26.731] |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.done_mib_s` | [4.834, 4.834, 4.854] | [4.834, 4.834, 4.834] |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.done_vs_ref_pct` | [-79.0636, -80.6887, -77.0911] | [-86.1747, -86.894, -84.9792] |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.ena_allowance_exceeded_sink` | 2863 | 15100 |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.peak_anon_mib_median` | 131.9609 | 123.7109 |
| changed | `rq5_perf.legs.us-east-1.tput.fluentbit.raw_mib_per_object_median` | 17.0932 | 17.0929 |
| changed | `rq5_perf.legs.us-east-1.tput.vector.archived_mib_s` | [9.435, 9.36, 10.085] | [9.435, 9.433, 9.831] |
| changed | `rq5_perf.legs.us-east-1.tput.vector.committed_mib_s` | [9.615, 9.238, 10.029] | [9.486, 9.348, 9.88] |
| changed | `rq5_perf.legs.us-east-1.tput.vector.compression_ratio_median` | 7.6873 | 7.6573 |
| changed | `rq5_perf.legs.us-east-1.tput.vector.cpu_cores_median` | 1.889 | 1.892 |
| changed | `rq5_perf.legs.us-east-1.tput.vector.cpu_per_gib_vs_ref_pct` | [750.5154, 704.9956, 787.4652] | [796.5214, 763.1133, 803.6914] |
| changed | `rq5_perf.legs.us-east-1.tput.vector.cpu_s_per_gib` | [203.792, 192.885, 205.748] | [205.662, 198.447, 207.108] |
| changed | `rq5_perf.legs.us-east-1.tput.vector.done_mib_s` | [9.485, 9.355, 10.029] | [9.486, 9.356, 9.88] |
| changed | `rq5_perf.legs.us-east-1.tput.vector.done_vs_ref_pct` | [-58.9198, -62.1085, -54.706] | [-72.87, -74.2815, -70.5239] |
| changed | `rq5_perf.legs.us-east-1.tput.vector.ena_allowance_exceeded_sink` | 5103 | 4453 |
| changed | `rq5_perf.legs.us-east-1.tput.vector.peak_anon_mib_median` | 559.7969 | 556.9336 |
| changed | `rq5_perf.legs.us-east-1.tput.vector.raw_mib_per_object_median` | 16.256 | 16.2609 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.archived_mib_s` | [22.747, 19.9, 26.248] | [33.76, 31.915, 36.09] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.committed_mib_s` | [22.955, 20.098, 26.579] | [34.091, 31.633, 36.427] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.compression_ratio_median` | 7.93 | 7.9292 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.cpu_cores_median` | 0.562 | 0.785 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.cpu_per_gib_vs_ref_pct` | [5.5006, -1.8697, 10.8614] | [4.1848, 2.8619, 4.7735] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.cpu_s_per_gib` | [25.279, 23.513, 25.667] | [23.9, 23.65, 24.012] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.data_objects_per_gib` | 77.0148 | 74.9334 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.done_mib_s` | [22.747, 19.933, 26.288] | [33.638, 31.69, 36.506] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.done_vs_ref_pct` | [-1.4812, -15.7079, 13.8551] | [-3.7952, -9.3665, 8.3457] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.done_vs_size_only_pct` | [-7.3668, -22.9927, 7.0533] | [-2.1895, -9.0897, 12.0503] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.ena_allowance_exceeded_sink` | 5031 | 6208 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.peak_anon_mib_median` | 224.3555 | 222.582 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.raw_mib_per_object_median` | 13.7482 | 16.1127 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.request_usd_per_gib_est` | 0.000924 | 0.000899 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-blake3-readback.sink_ec2_usd_per_gib` | 0.00084 | 0.000568 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.archived_mib_s` | [17.002, 15.912, 17.888] | [33.676, 31.069, 37.631] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.committed_mib_s` | [16.817, 15.85, 18.016] | [33.805, 31.023, 38.302] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.compression_ratio_median` | 7.7993 | 7.7991 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.cpu_cores_median` | 0.812 | 1.52 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.cpu_per_gib_vs_ref_pct` | [107.892, 98.8049, 118.2039] | [99.7777, 92.0488, 102.6748] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.cpu_s_per_gib` | [49.813, 48.885, 50.416] | [45.829, 44.056, 46.449] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.data_objects_per_gib` | 76.321 | 79.7902 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.done_mib_s` | [16.941, 15.912, 17.888] | [33.615, 31.069, 38.302] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.done_vs_ref_pct` | [-26.6274, -33.2854, -19.2124] | [-3.861, -11.1426, 12.7245] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.done_vs_size_only_pct` | [-31.0108, -38.767, -26.9042] | [-2.2564, -9.8064, 14.8261] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.ena_allowance_exceeded_sink` | 2813 | 3608 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.peak_anon_mib_median` | 206.6719 | 240.0078 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.raw_mib_per_object_median` | 13.8028 | 14.0278 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.request_usd_per_gib_est` | 0.000855 | 0.000894 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-gzip6.sink_ec2_usd_per_gib` | 0.001128 | 0.000569 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.archived_mib_s` | [23.613, 21.101, 25.032] | [35.482, 32.996, 36.874] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.committed_mib_s` | [23.01, 20.886, 25.144] | [34.787, 32.104, 36.993] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.compression_ratio_median` | 7.9299 | 7.9286 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.cpu_cores_median` | 0.54 | 0.783 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.cpu_s_per_gib` | [23.961, 23.008, 24.768] | [22.94, 22.825, 23.142] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.data_objects_per_gib` | 77.0148 | 76.321 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.done_mib_s` | [23.089, 21.101, 25.032] | [34.965, 32.182, 36.884] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.done_vs_size_only_pct` | [-5.9741, -18.7986, 2.2883] | [1.669, -8.876, 12.8953] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.ena_allowance_exceeded_sink` | 5022 | 8043 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.peak_anon_mib_median` | 220.2734 | 209.5625 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.raw_mib_per_object_median` | 13.6415 | 16.1124 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.request_usd_per_gib_est` | 0.000863 | 0.000855 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-sha256-store.sink_ec2_usd_per_gib` | 0.000828 | 0.000547 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.archived_mib_s` | [24.556, 23.643, 26.776] | [35.68, 31.817, 37.278] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.committed_mib_s` | [24.848, 23.077, 27.549] | [34.555, 31.58, 36.954] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.compression_ratio_median` | 7.9298 | 7.9284 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.cpu_cores_median` | 0.598 | 0.753 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.cpu_per_gib_vs_ref_pct` | [2.4832, -2.6001, 8.3099] | [-0.9241, -2.6053, 0.5038] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.cpu_s_per_gib` | [24.556, 24.008, 25.025] | [22.728, 22.393, 23.05] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.data_objects_per_gib` | 76.321 | 77.0148 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.done_mib_s` | [24.556, 23.324, 27.4] | [34.391, 31.593, 36.976] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.done_vs_ref_pct` | [6.3537, -2.2371, 23.1506] | [-1.6416, -11.4223, 9.7406] |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.ena_allowance_exceeded_sink` | 3652 | 4493 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.peak_anon_mib_median` | 227.7422 | 223.3008 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.raw_mib_per_object_median` | 13.6517 | 16.1126 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.request_usd_per_gib_est` | 0.000824 | 0.000832 |
| changed | `rq5_perf.legs.us-east-1.tput.vtop-size-only.sink_ec2_usd_per_gib` | 0.000778 | 0.000556 |
| changed | `rq5_perf.legs.us-east-1.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_scale.claims.aggregate_n8_mib_s` | [369.285, 366.37, 372.33] | [1372.1475, 1330.477, 1416.664] |
| changed | `rq5_scale.claims.efficiency_ci_high_max` | 1.0491 | 1.0674 |
| changed | `rq5_scale.claims.efficiency_ci_low_min` | 0.9821 | 0.944 |
| changed | `rq5_scale.claims.efficiency_n8` | [1.0194, 0.9875, 1.0449] | [0.9992, 0.944, 1.0493] |
| changed | `rq5_scale.claims.efficiency_point_range` | [1.015, 1.0242] | [0.9992, 1.0381] |
| changed | `rq5_scale.claims.peak_s3_attempts_per_s_n8` | 154 | 593 |
| changed | `rq5_scale.claims.per_engine_change_point_range` | [1.441, 2.3708] | [0.6968, 3.1162] |
| changed | `rq5_scale.control_size_only.per_engine_mib_s` | [48.5075, 48.1845, 48.74] | [173.9145, 168.635, 178.0235] |
| changed | `rq5_scale.control_size_only.sha256_vs_size_only_aggregate_pct` | [-4.7065, -5.7972, -3.8132] | [-2.426, -6.5935, 7.8286] |
| changed | `rq5_scale.control_size_only.sha256_vs_size_only_per_engine_pct` | [-4.5323, -5.694, -3.7325] | [-0.6141, -3.3612, 2.8168] |
| changed | `rq5_scale.per_n.1.aggregate_mib_s` | [45.28, 44.27, 46.669] | [171.6505, 163.4555, 180.277] |
| changed | `rq5_scale.per_n.1.ena_allowance_exceeded_sum` | 609 | 183 |
| changed | `rq5_scale.per_n.1.head_latency_ms_p50_median` | 13.364 | 13.28 |
| changed | `rq5_scale.per_n.1.host_cpu_busy_pct_median` | 25.188 | 70.913 |
| changed | `rq5_scale.per_n.1.per_engine_cores_median` | 0.4465 | 1.3626 |
| changed | `rq5_scale.per_n.1.per_engine_mib_s` | [45.28, 44.27, 46.669] | [171.6505, 163.4555, 180.277] |
| changed | `rq5_scale.per_n.1.put_latency_ms_p50_median` | 30.546 | 29.966 |
| changed | `rq5_scale.per_n.1.s3_attempts_per_s_median` | 16.275 | 53.46 |
| changed | `rq5_scale.per_n.1.s3_peak_attempts_per_s_max` | 21 | 77 |
| changed | `rq5_scale.per_n.1.window_mib_s_median` | 45.28 | 170.732 |
| changed | `rq5_scale.per_n.2.aggregate_mib_s` | [91.917, 90.5775, 93.363] | [356.396, 336.152, 358.992] |
| changed | `rq5_scale.per_n.2.efficiency` | [1.015, 0.9821, 1.0447] | [1.0381, 0.9581, 1.0664] |
| changed | `rq5_scale.per_n.2.ena_allowance_exceeded_sum` | 1222 | 670 |
| changed | `rq5_scale.per_n.2.head_latency_ms_p50_median` | 13.1007 | 13.1118 |
| changed | `rq5_scale.per_n.2.host_cpu_busy_pct_median` | 25.186 | 70.5005 |
| changed | `rq5_scale.per_n.2.per_engine_change_vs_n1_pct` | [1.441, -1.7299, 4.1428] | [3.1162, -2.2208, 7.699] |
| changed | `rq5_scale.per_n.2.per_engine_cores_median` | 0.4501 | 1.3563 |
| changed | `rq5_scale.per_n.2.per_engine_mib_s` | [45.9325, 45.6075, 46.3435] | [176.9995, 174.5615, 179.4725] |
| changed | `rq5_scale.per_n.2.put_latency_ms_p50_median` | 30.6863 | 30.7288 |
| changed | `rq5_scale.per_n.2.s3_attempts_per_s_median` | 32.85 | 109.125 |
| changed | `rq5_scale.per_n.2.s3_peak_attempts_per_s_max` | 40 | 152 |
| changed | `rq5_scale.per_n.2.start_skew_s_max` | 0.0126 | 0.007 |
| changed | `rq5_scale.per_n.2.window_mib_s_median` | 91.4785 | 351.192 |
| changed | `rq5_scale.per_n.2.window_overlap_fraction_min` | 0.979 | 0.9275 |
| changed | `rq5_scale.per_n.4.aggregate_mib_s` | [185.5, 182.88, 186.702] | [701.6695, 680.111, 712.79] |
| changed | `rq5_scale.per_n.4.efficiency` | [1.0242, 0.989, 1.0491] | [1.0219, 0.9632, 1.0674] |
| changed | `rq5_scale.per_n.4.ena_allowance_exceeded_sum` | 3124 | 1282 |
| changed | `rq5_scale.per_n.4.head_latency_ms_p50_median` | 12.9445 | 13.1165 |
| changed | `rq5_scale.per_n.4.host_cpu_busy_pct_median` | 25.0832 | 70.8795 |
| changed | `rq5_scale.per_n.4.per_engine_change_vs_n1_pct` | [2.3708, -0.9518, 4.8062] | [1.9948, -3.5255, 6.4282] |
| changed | `rq5_scale.per_n.4.per_engine_cores_median` | 0.4501 | 1.3569 |
| changed | `rq5_scale.per_n.4.per_engine_mib_s` | [46.3535, 45.8205, 46.6105] | [175.0745, 171.861, 179.315] |
| changed | `rq5_scale.per_n.4.put_latency_ms_p50_median` | 30.4975 | 30.36 |
| changed | `rq5_scale.per_n.4.s3_attempts_per_s_median` | 65.36 | 207.875 |
| changed | `rq5_scale.per_n.4.s3_peak_attempts_per_s_max` | 80 | 309 |
| changed | `rq5_scale.per_n.4.start_skew_s_max` | 0.0314 | 0.0091 |
| changed | `rq5_scale.per_n.4.window_mib_s_median` | 184.1845 | 688.869 |
| changed | `rq5_scale.per_n.4.window_overlap_fraction_min` | 0.9508 | 0.9152 |
| changed | `rq5_scale.per_n.8.aggregate_mib_s` | [369.285, 366.37, 372.33] | [1372.1475, 1330.477, 1416.664] |
| changed | `rq5_scale.per_n.8.efficiency` | [1.0194, 0.9875, 1.0449] | [0.9992, 0.944, 1.0493] |
| changed | `rq5_scale.per_n.8.ena_allowance_exceeded_sum` | 4142 | 3200 |
| changed | `rq5_scale.per_n.8.head_latency_ms_p50_median` | 13.0562 | 13.1022 |
| changed | `rq5_scale.per_n.8.host_cpu_busy_pct_median` | 25.1245 | 70.8325 |
| changed | `rq5_scale.per_n.8.per_engine_change_vs_n1_pct` | [2.2725, -1.1919, 4.6894] | [0.6968, -4.4941, 4.9226] |
| changed | `rq5_scale.per_n.8.per_engine_cores_median` | 0.4494 | 1.3558 |
| changed | `rq5_scale.per_n.8.per_engine_mib_s` | [46.309, 45.836, 46.478] | [172.8465, 170.253, 175.8756] |
| changed | `rq5_scale.per_n.8.put_latency_ms_p50_median` | 30.6668 | 30.1363 |
| changed | `rq5_scale.per_n.8.s3_attempts_per_s_median` | 128.82 | 404.255 |
| changed | `rq5_scale.per_n.8.s3_peak_attempts_per_s_max` | 154 | 593 |
| changed | `rq5_scale.per_n.8.start_skew_s_max` | 0.0121 | 0.0274 |
| changed | `rq5_scale.per_n.8.window_mib_s_median` | 366.3425 | 1339.258 |
| changed | `rq5_scale.per_n.8.window_overlap_fraction_min` | 0.9657 | 0.8983 |
| changed | `rq5_scale.session` | "20261122T032729Z-scale" | "20261123T074858Z-scale" |
| changed | `rq5_scale.vtop` | "0.10.4" | "0.11.1" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-al2023-linux-v0104.agree` | 53 | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-al2023-linux-v0104.comparable` | 53 | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-al2023-linux-v0104.differ` | [] | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-minio-v0104.agree` | 53 | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-minio-v0104.comparable` | 53 | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-minio-v0104.differ` | [] | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-minio-v0104-rep2.agree` | 53 | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-minio-v0104-rep2.comparable` | 53 | "\u2014" |
| removed | `rq5_tamper.agreement_with_local.20261122-local-minio-v0104-rep2.differ` | [] | "\u2014" |
| added | `rq5_tamper.agreement_with_local.20261123-local-al2023-linux-v0111.agree` | "\u2014" | 53 |
| added | `rq5_tamper.agreement_with_local.20261123-local-al2023-linux-v0111.comparable` | "\u2014" | 53 |
| added | `rq5_tamper.agreement_with_local.20261123-local-al2023-linux-v0111.differ` | "\u2014" | [] |
| added | `rq5_tamper.agreement_with_local.20261123-local-minio-v0111.agree` | "\u2014" | 53 |
| added | `rq5_tamper.agreement_with_local.20261123-local-minio-v0111.comparable` | "\u2014" | 53 |
| added | `rq5_tamper.agreement_with_local.20261123-local-minio-v0111.differ` | "\u2014" | [] |
| added | `rq5_tamper.agreement_with_local.20261123-local-minio-v0111-rep2.agree` | "\u2014" | 53 |
| added | `rq5_tamper.agreement_with_local.20261123-local-minio-v0111-rep2.comparable` | "\u2014" | 53 |
| added | `rq5_tamper.agreement_with_local.20261123-local-minio-v0111-rep2.differ` | "\u2014" | [] |
| removed | `rq5_tamper.engine_changes.[0].case` | "MAC-SWAP-OFF" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[0].observed` | "failed" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[0].verifier` | "vm_noledger" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[0].why` | "#882 (v0.10.3): verify-manifest binds a manifest to the key it names" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[1].case` | "MAC-SWAP-OFF" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[1].observed` | "failed" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[1].verifier` | "vm_ledger" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[1].why` | "#882 (v0.10.3): verify-manifest binds a manifest to the key it names" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[2].case` | "MAC-SWAP-ON" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[2].observed` | "failed" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[2].verifier` | "vm_noledger" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[2].why` | "#882 (v0.10.3): verify-manifest binds a manifest to the key it names" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[3].case` | "MAC-SWAP-ON" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[3].observed` | "failed" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[3].verifier` | "vm_ledger" | "\u2014" |
| removed | `rq5_tamper.engine_changes.[3].why` | "#882 (v0.10.3): verify-manifest binds a manifest to the key it names" | "\u2014" |
| removed | `rq5_tamper.local_differs.20261122-local-al2023-linux-v0104` | ["VER-SUSPEND-RUNNING"] | "\u2014" |
| removed | `rq5_tamper.local_differs.20261122-local-minio-v0104` | ["MAC-SWAP-OFF", "MAC-SWAP-ON", "VER-SUSPEND-RUNNING"] | "\u2014" |
| removed | `rq5_tamper.local_differs.20261122-local-minio-v0104-rep2` | ["MAC-SWAP-OFF", "MAC-SWAP-ON", "VER-SUSPEND-RUNNING"] | "\u2014" |
| added | `rq5_tamper.local_differs.20261123-local-al2023-linux-v0111` | "\u2014" | ["VER-SUSPEND-RUNNING"] |
| added | `rq5_tamper.local_differs.20261123-local-minio-v0111` | "\u2014" | ["VER-SUSPEND-RUNNING"] |
| added | `rq5_tamper.local_differs.20261123-local-minio-v0111-rep2` | "\u2014" | ["VER-SUSPEND-RUNNING"] |
| removed | `rq5_tamper.local_runs.20261122-local-al2023-linux-v0104.outcomes.DIFFERS` | 1 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-al2023-linux-v0104.outcomes.NOT CAUGHT (limit)` | 7 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-al2023-linux-v0104.outcomes.as expected` | 3 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-al2023-linux-v0104.outcomes.caught` | 30 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-al2023-linux-v0104.outcomes.caught + NOT CAUGHT (limit)` | 8 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-al2023-linux-v0104.outcomes.prevented` | 6 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-al2023-linux-v0104.where` | "local MinIO" | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104.outcomes.DIFFERS` | 3 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104.outcomes.NOT CAUGHT (limit)` | 7 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104.outcomes.as expected` | 3 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104.outcomes.caught` | 28 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104.outcomes.caught + NOT CAUGHT (limit)` | 8 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104.outcomes.prevented` | 6 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104.where` | "local MinIO" | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104-rep2.outcomes.DIFFERS` | 3 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104-rep2.outcomes.NOT CAUGHT (limit)` | 7 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104-rep2.outcomes.as expected` | 3 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104-rep2.outcomes.caught` | 28 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104-rep2.outcomes.caught + NOT CAUGHT (limit)` | 8 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104-rep2.outcomes.prevented` | 6 | "\u2014" |
| removed | `rq5_tamper.local_runs.20261122-local-minio-v0104-rep2.where` | "local MinIO" | "\u2014" |
| added | `rq5_tamper.local_runs.20261123-local-al2023-linux-v0111.outcomes.DIFFERS` | "\u2014" | 1 |
| added | `rq5_tamper.local_runs.20261123-local-al2023-linux-v0111.outcomes.NOT CAUGHT (limit)` | "\u2014" | 7 |
| added | `rq5_tamper.local_runs.20261123-local-al2023-linux-v0111.outcomes.as expected` | "\u2014" | 3 |
| added | `rq5_tamper.local_runs.20261123-local-al2023-linux-v0111.outcomes.caught` | "\u2014" | 30 |
| added | `rq5_tamper.local_runs.20261123-local-al2023-linux-v0111.outcomes.caught + NOT CAUGHT (limit)` | "\u2014" | 8 |
| added | `rq5_tamper.local_runs.20261123-local-al2023-linux-v0111.outcomes.prevented` | "\u2014" | 6 |
| added | `rq5_tamper.local_runs.20261123-local-al2023-linux-v0111.where` | "\u2014" | "local MinIO" |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111.outcomes.DIFFERS` | "\u2014" | 1 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111.outcomes.NOT CAUGHT (limit)` | "\u2014" | 7 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111.outcomes.as expected` | "\u2014" | 3 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111.outcomes.caught` | "\u2014" | 30 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111.outcomes.caught + NOT CAUGHT (limit)` | "\u2014" | 8 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111.outcomes.prevented` | "\u2014" | 6 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111.where` | "\u2014" | "local MinIO" |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111-rep2.outcomes.DIFFERS` | "\u2014" | 1 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111-rep2.outcomes.NOT CAUGHT (limit)` | "\u2014" | 7 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111-rep2.outcomes.as expected` | "\u2014" | 3 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111-rep2.outcomes.caught` | "\u2014" | 30 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111-rep2.outcomes.caught + NOT CAUGHT (limit)` | "\u2014" | 8 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111-rep2.outcomes.prevented` | "\u2014" | 6 |
| added | `rq5_tamper.local_runs.20261123-local-minio-v0111-rep2.where` | "\u2014" | "local MinIO" |
| removed | `rq5_tamper.local_suspend_running_writes.20261122-local-al2023-linux-v0104` | 1 | "\u2014" |
| removed | `rq5_tamper.local_suspend_running_writes.20261122-local-minio-v0104` | 1 | "\u2014" |
| removed | `rq5_tamper.local_suspend_running_writes.20261122-local-minio-v0104-rep2` | 1 | "\u2014" |
| added | `rq5_tamper.local_suspend_running_writes.20261123-local-al2023-linux-v0111` | "\u2014" | 1 |
| added | `rq5_tamper.local_suspend_running_writes.20261123-local-minio-v0111` | "\u2014" | 1 |
| added | `rq5_tamper.local_suspend_running_writes.20261123-local-minio-v0111-rep2` | "\u2014" | 1 |
| removed | `rq5_tamper.outcomes_raw.DIFFERS` | 2 | "\u2014" |
| removed | `rq5_tamper.outcomes_raw.NOT CAUGHT (limit)` | 7 | "\u2014" |
| removed | `rq5_tamper.outcomes_raw.as expected` | 3 | "\u2014" |
| removed | `rq5_tamper.outcomes_raw.caught` | 27 | "\u2014" |
| removed | `rq5_tamper.outcomes_raw.caught + NOT CAUGHT (limit)` | 8 | "\u2014" |
| removed | `rq5_tamper.outcomes_raw.prevented` | 6 | "\u2014" |
| removed | `rq5_tamper.outcomes_raw.skipped` | 2 | "\u2014" |
| changed | `rq5_tamper.run_id` | "20261122T021852Z-i-0e178e36bc660a51f" | "20261123T075008Z-i-0984271bb850a5b29" |
| changed | `rq5_tamper.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_tamper.vtop_commit` | "be5b419ed0658e217284e8324caaff31f39622c5" | "a7b4491e5b605551554c13a02978fd6319612b25" |
| changed | `rq5_wan.baseline_runs` | "research/experiments/rq5-cloud/cost/results/20261122T021852Z-i-0d197e09de6af68de/runs.jsonl" | "research/experiments/rq5-cloud/cost/results/20261123T075141Z-i-08103b83185393821/runs.jsonl" |
| changed | `rq5_wan.claims.cap2_store_of_cap_range` | [0.699, 0.821] | [0.859, 0.92] |
| changed | `rq5_wan.claims.loss5_x_native_range` | [7.95, 12.57] | [4.5, 8.16] |
| changed | `rq5_wan.claims.loss_failed_batches` | 1 | 0 |
| changed | `rq5_wan.claims.partition_first_commit_after_restore_s_range` | [2.031, 4.696] | [1.675, 4.059] |
| changed | `rq5_wan.claims.policed_seal_to_commit_over_300s_regions` | ["ap-southeast-2"] | ["eu-west-1", "sa-east-1", "ap-northeast-1", "ap-southeast-2"] |
| changed | `rq5_wan.claims.readback_change_pct_range` | [-36.4047, -22.9963] | [-39.466, -6.7941] |
| changed | `rq5_wan.claims.readback_drain_tc2_over_cap2_range` | [1.69, 1.79] | [1.74, 1.85] |
| changed | `rq5_wan.claims.readback_slowdown_increases_with_rtt` | false | true |
| changed | `rq5_wan.claims.rtt_ms_range` | [66.325, 196.05] | [66.16, 200.955] |
| changed | `rq5_wan.claims.sigkill_restart_drain_s_range` | [6.44, 16.239] | [3.13, 6.553] |
| changed | `rq5_wan.claims.size_only_mib_s_range` | [6.756, 11.7845] | [18.5755, 23.123] |
| changed | `rq5_wan.claims.size_only_vs_us_east_1_pct_range` | [-67.488, -43.2892] | [-30.982, -14.0856] |
| changed | `rq5_wan.claims.store_change_pct_range` | [-9.9652, -2.8851] | [-19.6899, -0.1124] |
| changed | `rq5_wan.claims.store_resolved_regions` | ["sa-east-1", "ap-northeast-1", "ap-southeast-2"] | ["ap-northeast-1", "ap-southeast-2"] |
| changed | `rq5_wan.claims.tc10_store_of_cap_range` | [0.307, 0.466] | [0.596, 0.742] |
| changed | `rq5_wan.claims.tc2_store_of_cap_range` | [0.658, 0.82] | [0.848, 0.899] |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/blake3-readback.drain_s` | 13.666 | 7.639 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/blake3-readback.mib_s` | 5.123 | 9.166 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/blake3-readback.of_cap` | 0.301 | 0.538 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/blake3-readback.rx_mbit_s` | 3.221 | 5.904 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/blake3-readback.tx_mbit_s` | 3.248 | 5.877 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/blake3-readback.upload_body_mbit_s` | 3.01 | 5.385 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/sha256-store.drain_s` | 10.846 | 6.104 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/sha256-store.mib_s` | 6.455 | 11.472 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/sha256-store.of_cap` | 0.379 | 0.674 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/sha256-store.rx_mbit_s` | 0.093 | 0.274 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/sha256-store.tx_mbit_s` | 4.023 | 7.223 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap10/sha256-store.upload_body_mbit_s` | 3.793 | 6.74 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/blake3-readback.drain_s` | 30.474 | 24.607 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/blake3-readback.mib_s` | 2.298 | 2.845 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/blake3-readback.of_cap` | 0.675 | 0.836 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/blake3-readback.rx_mbit_s` | 1.45 | 1.859 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/blake3-readback.tx_mbit_s` | 1.466 | 1.832 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/blake3-readback.upload_body_mbit_s` | 1.35 | 1.672 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/sha256-store.drain_s` | 27.828 | 23.281 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/sha256-store.mib_s` | 2.516 | 3.007 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/sha256-store.of_cap` | 0.739 | 0.883 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/sha256-store.rx_mbit_s` | 0.045 | 0.113 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/sha256-store.tx_mbit_s` | 1.594 | 1.916 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.cap2/sha256-store.upload_body_mbit_s` | 1.478 | 1.767 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/blake3-readback.calibration` | [6.114, 6.483] | [6.694, 7.532] |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/blake3-readback.drain_s` | 20.355 | 12.285 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/blake3-readback.mib_s` | 3.44 | 5.699 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/blake3-readback.of_cap` | 0.202 | 0.335 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/blake3-readback.rx_mbit_s` | 2.353 | 3.702 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/blake3-readback.tx_mbit_s` | 2.232 | 3.697 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/blake3-readback.upload_body_mbit_s` | 2.021 | 3.348 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/sha256-store.calibration` | [6.114, 6.483] | [6.694, 7.532] |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/sha256-store.drain_s` | 11.538 | 6.439 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/sha256-store.mib_s` | 6.068 | 10.875 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/sha256-store.of_cap` | 0.356 | 0.639 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/sha256-store.rx_mbit_s` | 0.109 | 0.288 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/sha256-store.tx_mbit_s` | 3.775 | 6.802 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc10/sha256-store.upload_body_mbit_s` | 3.565 | 6.389 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.calibration` | [1.827, 1.87] | [1.824, 1.871] |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.drain_s` | 51.475 | 44.045 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.mib_s` | 1.36 | 1.59 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.of_cap` | 0.4 | 0.467 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.rx_mbit_s` | 0.882 | 1.098 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.sdk_retries` | 0 | 2 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.tx_mbit_s` | 0.874 | 1.041 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/blake3-readback.upload_body_mbit_s` | 0.799 | 0.934 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/sha256-store.calibration` | [1.827, 1.87] | [1.824, 1.871] |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/sha256-store.drain_s` | 28.293 | 23.641 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/sha256-store.mib_s` | 2.475 | 2.962 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/sha256-store.of_cap` | 0.727 | 0.87 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/sha256-store.rx_mbit_s` | 0.045 | 0.097 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/sha256-store.tx_mbit_s` | 1.555 | 1.855 |
| changed | `rq5_wan.regions.ap-northeast-1.bandwidth.tc2/sha256-store.upload_body_mbit_s` | 1.454 | 1.74 |
| changed | `rq5_wan.regions.ap-northeast-1.commit` | "be5b419ed0658e217284e8324caaff31f39622c5" | "a7b4491e5b605551554c13a02978fd6319612b25" |
| changed | `rq5_wan.regions.ap-northeast-1.head_bucket_ms` | 157.18 | 152.8 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.jitter.drain_s` | 12.835 | 4.031 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.jitter.mib_s` | 5.455 | 17.369 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.jitter.x_native` | 1.35 | 1.21 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss1.drain_s` | 32.468 | 8.02 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss1.mib_s` | 2.156 | 8.731 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss1.x_native` | 3.41 | 2.4 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss5.drain_s` | 119.832 | 27.244 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss5.failed_batches` | 1 | 0 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss5.mib_s` | 0.584 | 2.57 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss5.sdk_retries` | 0 | 1 |
| changed | `rq5_wan.regions.ap-northeast-1.loss.loss5.x_native` | 12.57 | 8.16 |
| changed | `rq5_wan.regions.ap-northeast-1.native.blake3-readback.cpu_s` | 0.824 | 0.787 |
| changed | `rq5_wan.regions.ap-northeast-1.native.blake3-readback.drain_s` | 12.853 | 4.583 |
| changed | `rq5_wan.regions.ap-northeast-1.native.blake3-readback.mib_s` | [5.4475, 5.3215, 5.531] | [15.2885, 14.476, 15.829] |
| changed | `rq5_wan.regions.ap-northeast-1.native.blake3-readback.tx_mbit_s` | 3.441 | 9.732 |
| changed | `rq5_wan.regions.ap-northeast-1.native.blake3-readback.vs_size_only_pct` | [-31.8168, -33.7568, -29.6624] | [-30.7194, -34.5488, -27.9533] |
| changed | `rq5_wan.regions.ap-northeast-1.native.blake3-readback.vs_us_east_1_pct` | [-71.0809, -71.8397, -70.5359] | [-40.2244, -43.9241, -37.3518] |
| changed | `rq5_wan.regions.ap-northeast-1.native.sha256-store.cpu_s` | 0.748 | 0.717 |
| changed | `rq5_wan.regions.ap-northeast-1.native.sha256-store.drain_s` | 9.535 | 3.338 |
| changed | `rq5_wan.regions.ap-northeast-1.native.sha256-store.mib_s` | [7.343, 7.1945, 7.4765] | [20.973, 19.73, 21.333] |
| changed | `rq5_wan.regions.ap-northeast-1.native.sha256-store.tx_mbit_s` | 4.611 | 13.13 |
| changed | `rq5_wan.regions.ap-northeast-1.native.sha256-store.vs_size_only_pct` | [-8.0919, -10.25, -4.8053] | [-4.9598, -10.5993, -3.1957] |
| changed | `rq5_wan.regions.ap-northeast-1.native.sha256-store.vs_us_east_1_pct` | [-64.2224, -65.0001, -63.3234] | [-20.9595, -25.644, -19.4262] |
| changed | `rq5_wan.regions.ap-northeast-1.native.size-only.cpu_s` | 0.763 | 0.718 |
| changed | `rq5_wan.regions.ap-northeast-1.native.size-only.drain_s` | 8.764 | 3.173 |
| changed | `rq5_wan.regions.ap-northeast-1.native.size-only.mib_s` | [7.9895, 7.783, 8.075] | [22.0675, 21.873, 22.334] |
| changed | `rq5_wan.regions.ap-northeast-1.native.size-only.tx_mbit_s` | 4.963 | 13.852 |
| changed | `rq5_wan.regions.ap-northeast-1.native.size-only.vs_us_east_1_pct` | [-61.552, -62.6715, -60.9705] | [-18.0074, -19.5811, -15.1052] |
| changed | `rq5_wan.regions.ap-northeast-1.native_put_get_mbit_s` | [12.128, 15.581] | [10.885, 7.353] |
| changed | `rq5_wan.regions.ap-northeast-1.partition.batch_failed` | 1 | 5 |
| changed | `rq5_wan.regions.ap-northeast-1.partition.drain_after_restore_s` | 9.485 | 4.019 |
| changed | `rq5_wan.regions.ap-northeast-1.partition.first_commit_after_restore_s` | 2.697 | 3.998 |
| changed | `rq5_wan.regions.ap-northeast-1.partition.sdk_retry_attempts` | 3 | 21 |
| changed | `rq5_wan.regions.ap-northeast-1.partition.tx_resumed_after_restore_s` | 1.047 | 0.773 |
| changed | `rq5_wan.regions.ap-northeast-1.policed.policed.drain_s` | 535.8947 | 424.2347 |
| changed | `rq5_wan.regions.ap-northeast-1.policed.policed.old_deadline_exceeded` | false | true |
| changed | `rq5_wan.regions.ap-northeast-1.policed.policed.seal_to_commit_max_s` | 294.917 | 424.038 |
| changed | `rq5_wan.regions.ap-northeast-1.policed.policed.tx_mbit_s` | 0.527 | 0.668 |
| changed | `rq5_wan.regions.ap-northeast-1.policed.policed-fixed.sdk_retry_attempts` | 2 | 5 |
| changed | `rq5_wan.regions.ap-northeast-1.policed.policed-fixed.tx_mbit_s` | 0.696 | 0.87 |
| changed | `rq5_wan.regions.ap-northeast-1.rtt_ms_end` | 147.6 | 146.9 |
| changed | `rq5_wan.regions.ap-northeast-1.rtt_ms_per_run_median` | 146.86 | 148.065 |
| changed | `rq5_wan.regions.ap-northeast-1.rtt_ms_start` | 148.14 | 148.1 |
| changed | `rq5_wan.regions.ap-northeast-1.sigkill.blake3-readback.replays` | 1 | 4 |
| changed | `rq5_wan.regions.ap-northeast-1.sigkill.blake3-readback.restart_drain_s` | 12.083 | 4.742 |
| changed | `rq5_wan.regions.ap-northeast-1.sigkill.sha256-store.replays` | 1 | 4 |
| changed | `rq5_wan.regions.ap-northeast-1.sigkill.sha256-store.restart_drain_s` | 9.302 | 3.258 |
| changed | `rq5_wan.regions.ap-northeast-1.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/blake3-readback.drain_s` | 16.752 | 8.481 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/blake3-readback.mib_s` | 4.18 | 8.256 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/blake3-readback.of_cap` | 0.246 | 0.485 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/blake3-readback.rx_mbit_s` | 2.646 | 5.323 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/blake3-readback.tx_mbit_s` | 2.635 | 5.272 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/blake3-readback.upload_body_mbit_s` | 2.456 | 4.85 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/sha256-store.drain_s` | 12.8 | 6.586 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/sha256-store.mib_s` | 5.47 | 10.632 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/sha256-store.of_cap` | 0.321 | 0.625 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/sha256-store.rx_mbit_s` | 0.082 | 0.274 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/sha256-store.tx_mbit_s` | 3.417 | 6.691 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap10/sha256-store.upload_body_mbit_s` | 3.214 | 6.246 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/blake3-readback.drain_s` | 33.282 | 25.804 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/blake3-readback.mib_s` | 2.104 | 2.713 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/blake3-readback.of_cap` | 0.618 | 0.797 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/blake3-readback.rx_mbit_s` | 1.345 | 1.773 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/blake3-readback.tx_mbit_s` | 1.334 | 1.749 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/blake3-readback.upload_body_mbit_s` | 1.236 | 1.594 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/sha256-store.drain_s` | 29.445 | 23.938 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/sha256-store.mib_s` | 2.378 | 2.925 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/sha256-store.of_cap` | 0.699 | 0.859 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/sha256-store.rx_mbit_s` | 0.049 | 0.105 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/sha256-store.tx_mbit_s` | 1.504 | 1.86 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.cap2/sha256-store.upload_body_mbit_s` | 1.397 | 1.718 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/blake3-readback.calibration` | [5.723, 5.655] | [6.045, 6.943] |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/blake3-readback.drain_s` | 24.148 | 13.527 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/blake3-readback.mib_s` | 2.899 | 5.176 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/blake3-readback.of_cap` | 0.17 | 0.304 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/blake3-readback.rx_mbit_s` | 2.065 | 3.466 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/blake3-readback.tx_mbit_s` | 1.884 | 3.355 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/blake3-readback.upload_body_mbit_s` | 1.704 | 3.041 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/sha256-store.calibration` | [5.723, 5.655] | [6.045, 6.943] |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/sha256-store.drain_s` | 13.398 | 6.901 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/sha256-store.mib_s` | 5.226 | 10.146 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/sha256-store.of_cap` | 0.307 | 0.596 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/sha256-store.rx_mbit_s` | 0.091 | 0.264 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/sha256-store.tx_mbit_s` | 3.254 | 6.359 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc10/sha256-store.upload_body_mbit_s` | 3.07 | 5.961 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.calibration` | [1.787, 1.847] | [1.784, 1.846] |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.drain_s` | 56.372 | 44.897 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.mib_s` | 1.242 | 1.559 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.of_cap` | 0.365 | 0.458 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.rx_mbit_s` | 0.827 | 1.082 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.sdk_retries` | 5 | 0 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.tx_mbit_s` | 0.8 | 1.014 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/blake3-readback.upload_body_mbit_s` | 0.73 | 0.916 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.calibration` | [1.787, 1.847] | [1.784, 1.846] |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.drain_s` | 31.249 | 24.272 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.mib_s` | 2.241 | 2.885 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.of_cap` | 0.658 | 0.848 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.rx_mbit_s` | 0.043 | 0.097 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.sdk_retries` | 3 | 0 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.tx_mbit_s` | 1.41 | 1.822 |
| changed | `rq5_wan.regions.ap-southeast-2.bandwidth.tc2/sha256-store.upload_body_mbit_s` | 1.316 | 1.695 |
| changed | `rq5_wan.regions.ap-southeast-2.commit` | "be5b419ed0658e217284e8324caaff31f39622c5" | "a7b4491e5b605551554c13a02978fd6319612b25" |
| changed | `rq5_wan.regions.ap-southeast-2.head_bucket_ms` | 199.99 | 210.24 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.jitter.drain_s` | 12.243 | 5.247 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.jitter.mib_s` | 5.719 | 13.345 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.jitter.x_native` | 1.08 | 1.12 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss1.drain_s` | 41.209 | 9.887 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss1.mib_s` | 1.699 | 7.082 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss1.sdk_retries` | 2 | 0 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss1.x_native` | 3.65 | 2.11 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss5.drain_s` | 136.471 | 28.88 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss5.mib_s` | 0.513 | 2.424 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss5.sdk_retries` | 1 | 0 |
| changed | `rq5_wan.regions.ap-southeast-2.loss.loss5.x_native` | 12.08 | 6.15 |
| changed | `rq5_wan.regions.ap-southeast-2.native.blake3-readback.cpu_s` | 0.838 | 0.789 |
| changed | `rq5_wan.regions.ap-southeast-2.native.blake3-readback.drain_s` | 16.295 | 6.228 |
| changed | `rq5_wan.regions.ap-southeast-2.native.blake3-readback.mib_s` | [4.2965, 4.184, 4.3665] | [11.2445, 10.6965, 11.6915] |
| changed | `rq5_wan.regions.ap-southeast-2.native.blake3-readback.tx_mbit_s` | 2.719 | 7.163 |
| changed | `rq5_wan.regions.ap-southeast-2.native.blake3-readback.vs_size_only_pct` | [-36.4047, -38.2962, -32.0724] | [-39.466, -42.8737, -34.0692] |
| changed | `rq5_wan.regions.ap-southeast-2.native.blake3-readback.vs_us_east_1_pct` | [-77.1912, -77.8505, -76.7566] | [-56.0358, -58.6277, -54.2261] |
| changed | `rq5_wan.regions.ap-southeast-2.native.sha256-store.cpu_s` | 0.792 | 0.76 |
| changed | `rq5_wan.regions.ap-southeast-2.native.sha256-store.drain_s` | 11.296 | 4.694 |
| changed | `rq5_wan.regions.ap-southeast-2.native.sha256-store.mib_s` | [6.198, 5.971, 6.249] | [14.918, 13.1715, 17.112] |
| changed | `rq5_wan.regions.ap-southeast-2.native.sha256-store.tx_mbit_s` | 3.87 | 9.386 |
| changed | `rq5_wan.regions.ap-southeast-2.native.sha256-store.vs_size_only_pct` | [-8.2593, -11.7956, -2.3664] | [-19.6899, -28.5053, -5.5131] |
| changed | `rq5_wan.regions.ap-southeast-2.native.sha256-store.vs_us_east_1_pct` | [-69.8012, -70.9531, -69.3124] | [-43.7789, -50.1731, -35.3581] |
| changed | `rq5_wan.regions.ap-southeast-2.native.size-only.cpu_s` | 0.794 | 0.745 |
| changed | `rq5_wan.regions.ap-southeast-2.native.size-only.drain_s` | 10.364 | 3.769 |
| changed | `rq5_wan.regions.ap-southeast-2.native.size-only.mib_s` | [6.756, 6.3115, 6.8544] | [18.5755, 16.836, 18.9825] |
| changed | `rq5_wan.regions.ap-southeast-2.native.size-only.tx_mbit_s` | 4.223 | 11.643 |
| changed | `rq5_wan.regions.ap-southeast-2.native.size-only.vs_us_east_1_pct` | [-67.488, -69.5824, -66.9306] | [-30.982, -36.9143, -28.3351] |
| changed | `rq5_wan.regions.ap-southeast-2.native_put_get_mbit_s` | [5.298, 7.712] | [8.892, 11.392] |
| changed | `rq5_wan.regions.ap-southeast-2.partition.batch_failed` | 1 | 5 |
| changed | `rq5_wan.regions.ap-southeast-2.partition.drain_after_restore_s` | 12.614 | 4.94 |
| changed | `rq5_wan.regions.ap-southeast-2.partition.first_commit_after_restore_s` | 4.696 | 4.059 |
| changed | `rq5_wan.regions.ap-southeast-2.partition.sdk_retry_attempts` | 3 | 19 |
| changed | `rq5_wan.regions.ap-southeast-2.partition.tx_resumed_after_restore_s` | 2.239 | 0.964 |
| changed | `rq5_wan.regions.ap-southeast-2.policed.policed.drain_s` | 644.8468 | 507.3444 |
| changed | `rq5_wan.regions.ap-southeast-2.policed.policed.seal_to_commit_max_s` | 329.396 | 505.139 |
| changed | `rq5_wan.regions.ap-southeast-2.policed.policed.tx_mbit_s` | 0.439 | 0.557 |
| changed | `rq5_wan.regions.ap-southeast-2.policed.policed-fixed.sdk_retry_attempts` | 2 | 4 |
| changed | `rq5_wan.regions.ap-southeast-2.policed.policed-fixed.tx_mbit_s` | 0.665 | 0.788 |
| changed | `rq5_wan.regions.ap-southeast-2.rtt_ms_end` | 196.05 | 201.59 |
| changed | `rq5_wan.regions.ap-southeast-2.rtt_ms_per_run_median` | 196.05 | 200.955 |
| changed | `rq5_wan.regions.ap-southeast-2.rtt_ms_start` | 195.67 | 200.98 |
| changed | `rq5_wan.regions.ap-southeast-2.sigkill.blake3-readback.replays` | 1 | 4 |
| changed | `rq5_wan.regions.ap-southeast-2.sigkill.blake3-readback.restart_drain_s` | 16.239 | 6.553 |
| changed | `rq5_wan.regions.ap-southeast-2.sigkill.sha256-store.replays` | 1 | 4 |
| changed | `rq5_wan.regions.ap-southeast-2.sigkill.sha256-store.restart_drain_s` | 11.193 | 5.08 |
| changed | `rq5_wan.regions.ap-southeast-2.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/blake3-readback.drain_s` | 9.705 | 5.989 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/blake3-readback.mib_s` | 7.214 | 11.692 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/blake3-readback.of_cap` | 0.424 | 0.687 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/blake3-readback.rx_mbit_s` | 4.517 | 6.036 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/blake3-readback.tx_mbit_s` | 4.546 | 7.398 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/blake3-readback.upload_body_mbit_s` | 4.239 | 6.869 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/sha256-store.drain_s` | 8.513 | 5.437 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/sha256-store.mib_s` | 8.225 | 12.878 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/sha256-store.of_cap` | 0.483 | 0.757 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/sha256-store.rx_mbit_s` | 0.096 | 0.288 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/sha256-store.tx_mbit_s` | 5.117 | 8.056 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap10/sha256-store.upload_body_mbit_s` | 4.832 | 7.566 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/blake3-readback.drain_s` | 26.449 | 23.01 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/blake3-readback.mib_s` | 2.647 | 3.043 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/blake3-readback.of_cap` | 0.777 | 0.894 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/blake3-readback.rx_mbit_s` | 1.543 | 1.856 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/blake3-readback.tx_mbit_s` | 1.688 | 1.943 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/blake3-readback.upload_body_mbit_s` | 1.555 | 1.788 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/sha256-store.drain_s` | 25.056 | 22.341 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/sha256-store.mib_s` | 2.794 | 3.134 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/sha256-store.of_cap` | 0.821 | 0.92 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/sha256-store.rx_mbit_s` | 0.047 | 0.102 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/sha256-store.tx_mbit_s` | 1.765 | 1.984 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.cap2/sha256-store.upload_body_mbit_s` | 1.642 | 1.841 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/blake3-readback.calibration` | [8.246, 8.801] | [8.161, 8.804] |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/blake3-readback.drain_s` | 14.079 | 10.013 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/blake3-readback.mib_s` | 4.973 | 6.993 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/blake3-readback.of_cap` | 0.292 | 0.411 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/blake3-readback.rx_mbit_s` | 3.205 | 4.543 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/blake3-readback.tx_mbit_s` | 3.2 | 4.539 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/blake3-readback.upload_body_mbit_s` | 2.922 | 4.108 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/sha256-store.calibration` | [8.246, 8.801] | [8.161, 8.804] |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/sha256-store.drain_s` | 8.836 | 5.544 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/sha256-store.mib_s` | 7.924 | 12.63 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/sha256-store.of_cap` | 0.466 | 0.742 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/sha256-store.rx_mbit_s` | 0.128 | 0.313 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/sha256-store.tx_mbit_s` | 4.936 | 7.912 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc10/sha256-store.upload_body_mbit_s` | 4.656 | 7.42 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/blake3-readback.calibration` | [1.895, 1.914] | [1.898, 1.914] |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/blake3-readback.drain_s` | 47.375 | 42.483 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/blake3-readback.mib_s` | 1.478 | 1.648 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/blake3-readback.of_cap` | 0.434 | 0.484 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/blake3-readback.rx_mbit_s` | 0.944 | 1.126 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/blake3-readback.tx_mbit_s` | 0.954 | 1.074 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/blake3-readback.upload_body_mbit_s` | 0.868 | 0.968 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/sha256-store.calibration` | [1.895, 1.914] | [1.898, 1.914] |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/sha256-store.drain_s` | 25.098 | 22.873 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/sha256-store.mib_s` | 2.79 | 3.061 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/sha256-store.of_cap` | 0.82 | 0.899 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/sha256-store.rx_mbit_s` | 0.051 | 0.099 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/sha256-store.tx_mbit_s` | 1.749 | 1.923 |
| changed | `rq5_wan.regions.eu-west-1.bandwidth.tc2/sha256-store.upload_body_mbit_s` | 1.639 | 1.798 |
| changed | `rq5_wan.regions.eu-west-1.commit` | "be5b419ed0658e217284e8324caaff31f39622c5" | "a7b4491e5b605551554c13a02978fd6319612b25" |
| changed | `rq5_wan.regions.eu-west-1.head_bucket_ms` | 77.59 | 73.09 |
| changed | `rq5_wan.regions.eu-west-1.loss.jitter.drain_s` | 7.832 | 3.539 |
| changed | `rq5_wan.regions.eu-west-1.loss.jitter.mib_s` | 8.94 | 19.785 |
| changed | `rq5_wan.regions.eu-west-1.loss.jitter.x_native` | 1.28 | 1.17 |
| changed | `rq5_wan.regions.eu-west-1.loss.loss1.drain_s` | 13.403 | 6.411 |
| changed | `rq5_wan.regions.eu-west-1.loss.loss1.mib_s` | 5.224 | 10.922 |
| changed | `rq5_wan.regions.eu-west-1.loss.loss1.x_native` | 2.19 | 2.12 |
| changed | `rq5_wan.regions.eu-west-1.loss.loss5.drain_s` | 48.619 | 13.644 |
| changed | `rq5_wan.regions.eu-west-1.loss.loss5.mib_s` | 1.44 | 5.132 |
| changed | `rq5_wan.regions.eu-west-1.loss.loss5.x_native` | 7.95 | 4.5 |
| changed | `rq5_wan.regions.eu-west-1.native.blake3-readback.cpu_s` | 0.767 | 0.8 |
| changed | `rq5_wan.regions.eu-west-1.native.blake3-readback.drain_s` | 7.716 | 3.249 |
| changed | `rq5_wan.regions.eu-west-1.native.blake3-readback.mib_s` | [9.0745, 8.803, 9.225] | [21.552, 20.886, 22.0945] |
| changed | `rq5_wan.regions.eu-west-1.native.blake3-readback.tx_mbit_s` | 5.745 | 13.636 |
| changed | `rq5_wan.regions.eu-west-1.native.blake3-readback.vs_size_only_pct` | [-22.9963, -26.6495, -19.3391] | [-6.7941, -10.4489, -2.1113] |
| changed | `rq5_wan.regions.eu-west-1.native.blake3-readback.vs_us_east_1_pct` | [-51.8262, -53.3937, -50.8548] | [-15.7351, -18.9079, -12.4943] |
| changed | `rq5_wan.regions.eu-west-1.native.sha256-store.cpu_s` | 0.755 | 0.74 |
| changed | `rq5_wan.regions.eu-west-1.native.sha256-store.drain_s` | 6.118 | 3.031 |
| changed | `rq5_wan.regions.eu-west-1.native.sha256-store.mib_s` | [11.4445, 11.2285, 11.67] | [23.097, 22.486, 23.2325] |
| changed | `rq5_wan.regions.eu-west-1.native.sha256-store.tx_mbit_s` | 7.155 | 14.067 |
| changed | `rq5_wan.regions.eu-west-1.native.sha256-store.vs_size_only_pct` | [-2.8851, -7.1217, 1.69] | [-0.1124, -4.1949, 3.9108] |
| changed | `rq5_wan.regions.eu-west-1.native.sha256-store.vs_us_east_1_pct` | [-44.2385, -45.2433, -42.9555] | [-12.9548, -15.7026, -11.8422] |
| changed | `rq5_wan.regions.eu-west-1.native.size-only.cpu_s` | 0.762 | 0.722 |
| changed | `rq5_wan.regions.eu-west-1.native.size-only.drain_s` | 5.941 | 3.028 |
| changed | `rq5_wan.regions.eu-west-1.native.size-only.mib_s` | [11.7845, 11.288, 12.299] | [23.123, 22.246, 23.8555] |
| changed | `rq5_wan.regions.eu-west-1.native.size-only.tx_mbit_s` | 7.297 | 14.105 |
| changed | `rq5_wan.regions.eu-west-1.native.size-only.vs_us_east_1_pct` | [-43.2892, -45.7907, -40.6906] | [-14.0856, -17.6659, -10.4477] |
| changed | `rq5_wan.regions.eu-west-1.native_put_get_mbit_s` | [17.579, 23.704] | [24.888, 32.803] |
| changed | `rq5_wan.regions.eu-west-1.partition.batch_failed` | 1 | 5 |
| changed | `rq5_wan.regions.eu-west-1.partition.drain_after_restore_s` | 6.531 | 2.031 |
| changed | `rq5_wan.regions.eu-west-1.partition.first_commit_after_restore_s` | 2.031 | 1.675 |
| changed | `rq5_wan.regions.eu-west-1.partition.sdk_retry_attempts` | 3 | 21 |
| changed | `rq5_wan.regions.eu-west-1.partition.tx_resumed_after_restore_s` | 0.877 | 0.444 |
| changed | `rq5_wan.regions.eu-west-1.policed.policed.drain_s` | 361.1974 | 325.351 |
| changed | `rq5_wan.regions.eu-west-1.policed.policed.old_deadline_exceeded` | false | true |
| changed | `rq5_wan.regions.eu-west-1.policed.policed.seal_to_commit_max_s` | 189.397 | 325.207 |
| changed | `rq5_wan.regions.eu-west-1.policed.policed.tx_mbit_s` | 0.781 | 0.867 |
| changed | `rq5_wan.regions.eu-west-1.policed.policed-fixed.sdk_retry_attempts` | 2 | 4 |
| changed | `rq5_wan.regions.eu-west-1.policed.policed-fixed.tx_mbit_s` | 0.894 | 0.969 |
| changed | `rq5_wan.regions.eu-west-1.rtt_ms_end` | 66.93 | 66.46 |
| changed | `rq5_wan.regions.eu-west-1.rtt_ms_per_run_median` | 66.325 | 66.16 |
| changed | `rq5_wan.regions.eu-west-1.rtt_ms_start` | 67.33 | 66.07 |
| changed | `rq5_wan.regions.eu-west-1.sigkill.blake3-readback.replays` | 1 | 4 |
| changed | `rq5_wan.regions.eu-west-1.sigkill.blake3-readback.restart_drain_s` | 7.594 | 3.282 |
| changed | `rq5_wan.regions.eu-west-1.sigkill.sha256-store.replays` | 1 | 4 |
| changed | `rq5_wan.regions.eu-west-1.sigkill.sha256-store.restart_drain_s` | 6.44 | 3.13 |
| changed | `rq5_wan.regions.eu-west-1.vtop` | "0.10.4" | "0.11.1" |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/blake3-readback.drain_s` | 12.047 | 6.865 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/blake3-readback.mib_s` | 5.812 | 10.199 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/blake3-readback.of_cap` | 0.342 | 0.599 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/blake3-readback.rx_mbit_s` | 3.327 | 6.57 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/blake3-readback.tx_mbit_s` | 3.677 | 6.524 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/blake3-readback.upload_body_mbit_s` | 3.415 | 5.992 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/sha256-store.drain_s` | 9.736 | 5.775 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/sha256-store.mib_s` | 7.192 | 12.124 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/sha256-store.of_cap` | 0.422 | 0.712 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/sha256-store.rx_mbit_s` | 0.096 | 0.296 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/sha256-store.tx_mbit_s` | 4.502 | 7.607 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap10/sha256-store.upload_body_mbit_s` | 4.225 | 7.123 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/blake3-readback.drain_s` | 28.546 | 23.895 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/blake3-readback.mib_s` | 2.453 | 2.93 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/blake3-readback.of_cap` | 0.721 | 0.861 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/blake3-readback.rx_mbit_s` | 1.55 | 1.913 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/blake3-readback.tx_mbit_s` | 1.557 | 1.886 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/blake3-readback.upload_body_mbit_s` | 1.441 | 1.722 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/sha256-store.drain_s` | 26.501 | 22.837 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/sha256-store.mib_s` | 2.642 | 3.066 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/sha256-store.of_cap` | 0.776 | 0.9 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/sha256-store.rx_mbit_s` | 0.057 | 0.106 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/sha256-store.tx_mbit_s` | 1.668 | 1.946 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.cap2/sha256-store.upload_body_mbit_s` | 1.552 | 1.801 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/blake3-readback.calibration` | [7.154, 6.972] | [6.501, 7.559] |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/blake3-readback.drain_s` | 17.073 | 11.59 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/blake3-readback.mib_s` | 4.101 | 6.041 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/blake3-readback.of_cap` | 0.241 | 0.355 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/blake3-readback.rx_mbit_s` | 2.686 | 4.214 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/blake3-readback.tx_mbit_s` | 2.665 | 3.916 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/blake3-readback.upload_body_mbit_s` | 2.409 | 3.549 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/sha256-store.calibration` | [7.154, 6.972] | [6.501, 7.559] |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/sha256-store.drain_s` | 10.373 | 6.006 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/sha256-store.mib_s` | 6.75 | 11.657 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/sha256-store.of_cap` | 0.397 | 0.685 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/sha256-store.rx_mbit_s` | 0.11 | 0.3 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/sha256-store.tx_mbit_s` | 4.198 | 7.272 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc10/sha256-store.upload_body_mbit_s` | 3.966 | 6.849 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/blake3-readback.calibration` | [1.852, 1.885] | [1.867, 1.901] |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/blake3-readback.drain_s` | 49.391 | 43.284 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/blake3-readback.mib_s` | 1.418 | 1.618 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/blake3-readback.of_cap` | 0.416 | 0.475 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/blake3-readback.rx_mbit_s` | 0.915 | 1.119 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/blake3-readback.tx_mbit_s` | 0.908 | 1.058 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/blake3-readback.upload_body_mbit_s` | 0.833 | 0.95 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/sha256-store.calibration` | [1.852, 1.885] | [1.867, 1.901] |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/sha256-store.drain_s` | 26.738 | 23.325 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/sha256-store.mib_s` | 2.619 | 3.002 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/sha256-store.of_cap` | 0.769 | 0.882 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/sha256-store.rx_mbit_s` | 0.048 | 0.098 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/sha256-store.tx_mbit_s` | 1.633 | 1.889 |
| changed | `rq5_wan.regions.sa-east-1.bandwidth.tc2/sha256-store.upload_body_mbit_s` | 1.538 | 1.764 |
| changed | `rq5_wan.regions.sa-east-1.commit` | "be5b419ed0658e217284e8324caaff31f39622c5" | "a7b4491e5b605551554c13a02978fd6319612b25" |
| changed | `rq5_wan.regions.sa-east-1.head_bucket_ms` | 117.73 | 116.09 |
| changed | `rq5_wan.regions.sa-east-1.loss.jitter.drain_s` | 9.239 | 3.554 |
| changed | `rq5_wan.regions.sa-east-1.loss.jitter.mib_s` | 7.578 | 19.698 |
| changed | `rq5_wan.regions.sa-east-1.loss.jitter.x_native` | 1.14 | 1.09 |
| changed | `rq5_wan.regions.sa-east-1.loss.loss1.drain_s` | 25.002 | 7.092 |
| changed | `rq5_wan.regions.sa-east-1.loss.loss1.mib_s` | 2.8 | 9.872 |
| changed | `rq5_wan.regions.sa-east-1.loss.loss1.x_native` | 3.09 | 2.17 |
| changed | `rq5_wan.regions.sa-east-1.loss.loss5.drain_s` | 77.887 | 22.292 |
| changed | `rq5_wan.regions.sa-east-1.loss.loss5.mib_s` | 0.899 | 3.141 |
| changed | `rq5_wan.regions.sa-east-1.loss.loss5.sdk_retries` | 0 | 1 |
| changed | `rq5_wan.regions.sa-east-1.loss.loss5.x_native` | 9.64 | 6.81 |
| changed | `rq5_wan.regions.sa-east-1.native.blake3-readback.cpu_s` | 0.826 | 0.795 |
| changed | `rq5_wan.regions.sa-east-1.native.blake3-readback.drain_s` | 11.005 | 4.09 |
| changed | `rq5_wan.regions.sa-east-1.native.blake3-readback.mib_s` | [6.3615, 6.234, 6.623] | [17.1205, 16.6765, 17.42] |
| changed | `rq5_wan.regions.sa-east-1.native.blake3-readback.tx_mbit_s` | 4.027 | 10.909 |
| changed | `rq5_wan.regions.sa-east-1.native.blake3-readback.vs_size_only_pct` | [-33.8962, -35.5048, -31.1773] | [-23.9038, -26.0369, -19.4516] |
| changed | `rq5_wan.regions.sa-east-1.native.blake3-readback.vs_us_east_1_pct` | [-66.2287, -67.0641, -64.8378] | [-33.0616, -35.1892, -30.9024] |
| changed | `rq5_wan.regions.sa-east-1.native.sha256-store.cpu_s` | 0.773 | 0.775 |
| changed | `rq5_wan.regions.sa-east-1.native.sha256-store.drain_s` | 8.081 | 3.272 |
| changed | `rq5_wan.regions.sa-east-1.native.sha256-store.mib_s` | [8.6645, 8.35, 8.678] | [21.402, 21.182, 22.2885] |
| changed | `rq5_wan.regions.sa-east-1.native.sha256-store.tx_mbit_s` | 5.396 | 13.404 |
| changed | `rq5_wan.regions.sa-east-1.native.sha256-store.vs_size_only_pct` | [-9.9652, -13.2513, -9.6892] | [-4.8737, -6.9823, 2.4499] |
| changed | `rq5_wan.regions.sa-east-1.native.sha256-store.vs_us_east_1_pct` | [-57.7836, -59.4886, -57.3194] | [-19.3427, -20.8929, -15.9142] |
| changed | `rq5_wan.regions.sa-east-1.native.size-only.cpu_s` | 0.754 | 0.73 |
| changed | `rq5_wan.regions.sa-east-1.native.size-only.drain_s` | 7.275 | 3.112 |
| changed | `rq5_wan.regions.sa-east-1.native.size-only.mib_s` | [9.6235, 9.587, 9.6715] | [22.4985, 21.523, 22.908] |
| changed | `rq5_wan.regions.sa-east-1.native.size-only.tx_mbit_s` | 5.972 | 14.098 |
| changed | `rq5_wan.regions.sa-east-1.native.size-only.vs_us_east_1_pct` | [-53.6886, -54.1811, -53.2266] | [-16.406, -20.6706, -13.2768] |
| changed | `rq5_wan.regions.sa-east-1.native_put_get_mbit_s` | [15.978, 20.6] | [10.394, 14.729] |
| changed | `rq5_wan.regions.sa-east-1.partition.batch_failed` | 1 | 5 |
| changed | `rq5_wan.regions.sa-east-1.partition.drain_after_restore_s` | 8.816 | 2.306 |
| changed | `rq5_wan.regions.sa-east-1.partition.first_commit_after_restore_s` | 2.947 | 1.74 |
| changed | `rq5_wan.regions.sa-east-1.partition.sdk_retry_attempts` | 3 | 16 |
| changed | `rq5_wan.regions.sa-east-1.partition.tx_resumed_after_restore_s` | 1.357 | 0.572 |
| changed | `rq5_wan.regions.sa-east-1.policed.policed.drain_s` | 446.6084 | 372.8879 |
| changed | `rq5_wan.regions.sa-east-1.policed.policed.old_deadline_exceeded` | false | true |
| changed | `rq5_wan.regions.sa-east-1.policed.policed.seal_to_commit_max_s` | 223.814 | 370.618 |
| changed | `rq5_wan.regions.sa-east-1.policed.policed.tx_mbit_s` | 0.634 | 0.76 |
| changed | `rq5_wan.regions.sa-east-1.policed.policed-fixed.sdk_retry_attempts` | 2 | 4 |
| changed | `rq5_wan.regions.sa-east-1.policed.policed-fixed.tx_mbit_s` | 0.797 | 0.919 |
| changed | `rq5_wan.regions.sa-east-1.rtt_ms_end` | 110.87 | 110.59 |
| changed | `rq5_wan.regions.sa-east-1.rtt_ms_per_run_median` | 110.785 | 110.73 |
| changed | `rq5_wan.regions.sa-east-1.rtt_ms_start` | 110.5 | 110.9 |
| changed | `rq5_wan.regions.sa-east-1.sigkill.blake3-readback.replays` | 1 | 4 |
| changed | `rq5_wan.regions.sa-east-1.sigkill.blake3-readback.restart_drain_s` | 11.628 | 4.187 |
| changed | `rq5_wan.regions.sa-east-1.sigkill.sha256-store.replays` | 1 | 4 |
| changed | `rq5_wan.regions.sa-east-1.sigkill.sha256-store.restart_drain_s` | 8.095 | 3.138 |
| changed | `rq5_wan.regions.sa-east-1.vtop` | "0.10.4" | "0.11.1" |
| expected | `vtop_commit` | "be5b419" | "a7b4491" |
