For folder ARADI:
	For folder search_distinguishers: We search for the 11-round related-key impossible boomerang distinguishers.
	For folder pre_sieving: We calculate the size of the set of the plaintext difference.
	For folder automatic_GK: We demonstrate how to construct a directed graph for the last three rounds, identify conditional subgraphs, and derive bit conditions for key recovery. By manually incorporating pre-guessed differentials and removing the bit conditions used for pre-guessing keys, we obtain the bit conditions as presented in (TABLE II) of this paper. Furthermore, we adopt an automatic key-guessing strategy to automatically generate the key recovery steps shown in (TABLE III).

For folder SKINNYe_v2:
	For folder search_distinguishers: We search for the 23-round related-key impossible boomerang distinguishers.
	For folder automatic_GK: We demonstrate in detail the entire process of analyzing SKINNYe_v2 using automated analysis techniques. We implemented automated graph plotting in the folder "visualization6_23_5", which automatically generates Figs. 19 and 20 in this paper to facilitate intuitive analysis and identify the known differentials exploited in the bit conditions. Secondly, we derived the corresponding bit conditions based on the positions of the known differentials in the folder "derive_conditions6_23_5", as presented in (TABLE IV) and (TABLE V) of this paper. Finally, we adopted an automatic key-guessing strategy to automatically generate the key recovery steps shown in (TABLE VI).
